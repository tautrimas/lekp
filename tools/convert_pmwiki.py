#!/usr/bin/env python3
"""One-off import: raw PmWiki page files (wiki.d) -> pandoc Markdown in content/."""

import argparse
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

GROUPS = ("Main", "News", "Profiles")
SKIPPED_PAGES = {"Main.FileTemplate", "Main.Main"}
SKIPPED_SUFFIXES = ("RecentChanges", "GroupAttributes")
COMMITS_URL = "https://github.com/tautrimas/lekp/commits/master"
IMAGE = r"[^\s|\[\]\"]+?\.(?:png|gif|jpe?g)"
CONVERTER_HTML = """```{=html}
<div id="lekp-converter"></div>
<script src="theme/converter.js"></script>
```"""


def read_page(path):
    fields = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        key, separator, value = line.partition("=")
        if separator:
            fields.setdefault(key, unquote(value))
    return fields


def page_key(name):
    words = re.split(r"[\s_]+", re.sub(r"[!?]", "", name.strip()))
    return "".join(word[:1].upper() + word[1:] for word in words)


def escape_markdown(text):
    return re.sub(r"([\\`*_\[\]<>$^~@#|])", r"\\\1", text)


class PageConverter:
    def __init__(self, group, name, titles):
        self.group = group
        self.name = name
        self.titles = titles
        self.stash = []

    def keep(self, markdown):
        self.stash.append(markdown)
        return f"\x02{len(self.stash) - 1}\x03"

    def restore(self, text):
        while "\x02" in text:
            text = re.sub(r"\x02(\d+)\x03", lambda m: self.stash[int(m[1])], text)
        return text

    def relative(self, path):
        return path if self.group == "Main" else f"../{path}"

    def page_path(self, group, name):
        return self.relative(f"{name}.md" if group == "Main" else f"{group}/{name}.md")

    def asset_url(self, url):
        url = url.replace("{$ImageDir}", "https://lekp.info/images")
        if url.startswith("Attach:"):
            return self.relative(f"uploads/{self.group}/{url[7:]}")
        local = re.match(r"https?://lekp\.info/((?:images|downloads|uploads)/.+)", url)
        return self.relative(local[1]) if local else url

    def resolve(self, target):
        """Return (url, default text); url is None for pages that never existed."""
        visible = re.sub(r"\([^)]*\)", "", target)
        target = re.sub(r"[()]", "", target).strip()
        if re.match(r"https?://|mailto:", target):
            return self.asset_url(target), visible
        if target.startswith("Attach:"):
            return self.asset_url(target), visible.removeprefix("Attach:")
        if "action=diff" in target:
            return f"{COMMITS_URL}/content/{self.name}.md", visible
        group, _, name = re.sub(r"[.:]", "/", target).rpartition("/")
        text = (name or group) if group else visible
        if "RecentChanges" in name:
            return COMMITS_URL, text
        if group in ("PmWiki", "Cookbook"):
            return f"https://www.pmwiki.org/wiki/{group}/{name}", text
        group = group or self.group
        key = page_key(name) if name else {"Main": "HomePage"}.get(group, group)
        if (group, key) == ("Main", "HomePage"):
            return self.relative("index.md"), text
        candidates = [group] if "/" in target else [group, "Main"]
        for candidate in candidates:
            if f"{candidate}.{key}" in self.titles:
                return self.page_path(candidate, key), text
        return None, text

    def image(self, url, alt="", width=None):
        title = f' "{alt}"' if alt else ""
        attributes = f"{{width={width}}}" if width else ""
        return self.keep(f"![{alt}]({self.asset_url(url)}{title}){attributes}")

    def link(self, match):
        body, suffix = match[1], match[2]
        target, separator, text = (part.strip() for part in body.partition("|"))
        url, default_text = self.resolve(target)
        if text == "#":
            text = self.keep(re.sub(r"^https?://", "", url))
        elif text == "+":
            key = Path(url).stem if url else target
            text = self.titles.get(f"Main.{key}") or default_text
        elif not separator:
            text = self.keep(escape_markdown(default_text))
        text = self.inline(text + suffix)
        return self.keep(f"[{text}]({url})") if url else text

    def inline(self, text):
        text = re.sub(r"\[\[((?:[^\[\]]|\[(?!\[))*?)\]\](\w*)", self.link, text)
        text = re.sub(r"(?<![\w(/])https?://[^\s\x02|)]+[^\s\x02|).,:]",
                      lambda m: self.keep(f"<{m[0]}>"), text)
        text = re.sub(r"[\\`*_\[\]<>$^~@#|](?![\-+^])", lambda m: self.keep("\\" + m[0]), text)
        text = re.sub(r"'\\?\^(.+?)\^'", r"^\1^", text)
        text = re.sub(r"'''''(.+?)'''''", r"***\1***", text)
        text = re.sub(r"'''(.+?)'''", r"**\1**", text)
        return re.sub(r"''(.+?)''", r"*\1*", text)

    def styled(self, text):
        """Resolve %wikistyle% prefixes, images and sized text on one line."""
        width = re.search(r"%[^%]*\bwidth=(\d+px)[^%]*%", text)
        is_gray, is_left_frame = "%gray%" in text, "%lframe" in text
        text = re.sub(r"%(?:item|apply|block|gray|width|img|lframe)\b[^%]*%\s*", "", text)
        image_width = width[1] if width and not is_left_frame else None
        text = re.sub(rf'((?:https?://|Attach:|\{{\$ImageDir\}}){IMAGE})"([^"]*)"',
                      lambda m: self.image(m[1], m[2], image_width), text)
        text = re.sub(rf"(?<!\S)((?:https?://|\{{\$ImageDir\}}|Attach:){IMAGE})(?!\S)",
                      lambda m: self.image(m[1]), text)
        text = re.sub(r"\[\+\+(.+?)\+\+\]", lambda m: self.keep(f"[{self.inline(m[1])}]{{.large}}"), text)
        text = self.inline(text)
        return re.sub(r"^((?:\\\S|[^ ])*.*)$", r"[\1]{.gray}", text) if is_gray else text

    def file_box(self, match):
        arguments = dict(re.findall(r'(\w+)="([^"]*)"', match[1]))
        file_name = arguments["FileName"]
        description = arguments["FileDesc"].replace("\\\\\n", " ")
        url = self.asset_url(f"Attach:{file_name}")
        return "\n" + self.keep(
            f"::: {{.frame .download}}\n**{escape_markdown(file_name)}** ({arguments['FileSize']})\n\n"
            f"{self.inline(description)}\n\n[Atsisiųsti]({url}){{.button}}\n:::") + "\n"

    def protect_literals(self, text):
        def code(match):
            body = re.sub(r"\[=(.*?)=\]", r"\1", match[1]).replace("'''", "").strip()
            return self.keep(f"`` {body} ``" if "`" in body else f"`{body}`")

        text = re.sub(r"^@@(.*)@@$", code, text, flags=re.M)
        text = re.sub(r"@@(.+?)@@", code, text)
        text = re.sub(r"(?:%block[^%]*%)?\[@\n(.*?)\n?@\]",
                      lambda m: self.keep(f"```\n{m[1]}\n```"), text, flags=re.S)
        text = re.sub(r"\[@(.*?)@\]", code, text)
        return re.sub(r"\[=(.*?)=\]", lambda m: self.keep(escape_markdown(m[1])), text)

    def convert(self, text):
        text = self.protect_literals(text)
        text = re.sub(r"\(:comment .*?:\)\n?", "", text)
        text = re.sub(r"\(:(?:title|description) .*?:\)\n?", "", text)
        text = re.sub(r"\(:include FileTemplate (.*?):\)", self.file_box, text, flags=re.S)
        text = text.replace("(:converter_lekp:)", self.keep(CONVERTER_HTML))

        blocks, previous_kind, open_blocks = [], "", 0
        in_paragraph_frame, item_indent = False, ""
        for raw_line in text.split("\n"):
            line = raw_line.strip()
            opening = re.match(r">>(.+?)<<(.*)$", line) or re.match(r"\(:div\d* (style=.+?):\)(.*)$", line)
            if opening:
                blocks += ["", self.open_block(opening[1]), ""]
                open_blocks += 1
                previous_kind, line = "", opening[2].strip()
            if line.startswith(">><<") or re.match(r"\(:div\d*end:\)", line):
                if open_blocks:
                    blocks += ["", ":::", ""]
                    open_blocks -= 1
                previous_kind = ""
                continue
            if line == "[[<<]]":
                blocks += ["", "::: clear", ":::", ""]
                previous_kind = ""
                continue
            if not line or line == "\\\\":
                if in_paragraph_frame:
                    blocks += ["", ":::"]
                    in_paragraph_frame = False
                blocks.append("")
                previous_kind = ""
                continue

            hard_break = line.endswith("\\\\")
            line = line.removesuffix("\\\\").strip()
            heading = re.match(r"(!{2,})\s*(.+)$", line)
            item = re.match(r"([*#]+)\s*(.+)$", line)
            if heading:
                blocks += ["", f"{'#' * len(heading[1])} {self.styled(heading[2])}", ""]
                previous_kind = ""
                continue
            if previous_kind == "item" and not item and blocks[-1].endswith("\\"):
                blocks.append(f"{item_indent}    {self.styled(line)}")
                continue
            if item:
                marker = "-" if item[1][-1] == "*" else "1."
                if previous_kind != "item":
                    blocks.append("")
                item_indent = "    " * (len(item[1]) - 1)
                blocks.append(f"{item_indent}{marker:<4}{self.styled(item[2])}")
                previous_kind = "item"
            else:
                if previous_kind == "item":
                    blocks.append("")
                if "%lframe" in line:
                    frame_width = re.search(r"%lframe width=(\d+)%?", line)[1]
                    blocks += ["", self.open_block(f"lframe width={frame_width}px"), ""]
                    in_paragraph_frame = True
                blocks.append(self.styled(line))
                previous_kind = "text"
            if hard_break:
                blocks[-1] += "\\"
        blocks += ["", ":::"] * open_blocks
        markdown = self.restore("\n".join(blocks))
        markdown = re.sub(r"\\\n(?=\n|:::|$)", "\n", markdown)
        return re.sub(r"\n{3,}", "\n\n", markdown).strip() + "\n"

    @staticmethod
    def open_block(arguments):
        style = re.match(r"""style=["'](.*)["']$""", arguments)
        if style:
            return f'::: {{style="{style[1]}"}}'
        classes = re.findall(r"\b[lr]?(?:frame|float)\b(?!=)", arguments)
        rules = [f"{key}: {quoted or plain}" for key, quoted, plain
                 in re.findall(r'(\w+)=(?:"([^"]*)"|(\S+))', arguments)]
        attributes = [f".{name}" for name in classes]
        if rules:
            attributes.append(f'style="{"; ".join(rules)}"')
        return f"::: {{{' '.join(attributes)}}}"


def front_matter(**fields):
    lines = [f'{key}: "{value}"' for key, value in fields.items() if value]
    return "\n".join(["---", *lines, "---", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wiki_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    arguments = parser.parse_args()

    pages = {}
    for path in sorted(arguments.wiki_dir.iterdir()):
        full_name = unicodedata.normalize("NFC", path.name)
        group = full_name.split(".")[0]
        if ("," in full_name or group not in GROUPS or full_name in SKIPPED_PAGES
                or full_name.endswith(SKIPPED_SUFFIXES)):
            continue
        fields = read_page(path)
        if fields.get("text"):
            pages[full_name] = fields
    titles = {name: fields.get("title", "").strip() for name, fields in pages.items()}

    for full_name, fields in pages.items():
        group, name = full_name.split(".", 1)
        text = unicodedata.normalize("NFC", fields["text"])
        converter = PageConverter(group, name, titles)
        redirect = re.search(r"\(:redirect ([^\s:]+):\)", text)
        description = re.search(r"\(:description (.*?):\)", text)
        modified = datetime.fromtimestamp(int(fields["time"]), timezone.utc)
        header = front_matter(
            title=titles[full_name] or re.sub(r"(?<=[a-zž])(?=[A-ZŽ])", " ", name),
            description=description and description[1],
            redirect=redirect and converter.resolve(redirect[1])[0],
            modified=f"{modified:%Y-%m-%d %H:%M}",
        )
        body = "" if redirect else "\n" + converter.convert(text)
        file_name = "index" if full_name == "Main.HomePage" else name
        output = arguments.output_dir / ("" if group == "Main" else group) / f"{file_name}.md"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(header + body, encoding="utf-8")
        print(output)


if __name__ == "__main__":
    main()
