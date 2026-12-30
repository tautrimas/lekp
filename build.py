#!/usr/bin/env python3
"""Build the static site: content/*.md + theme/ -> _site/."""

import argparse
import html
import json
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from string import Template
from urllib.parse import quote, unquote

CONTENT, THEME, OUTPUT = Path("content"), Path("theme"), Path("_site")
REPOSITORY = "https://github.com/tautrimas/lekp"
PANDOC_FORMAT = ("markdown-smart-tex_math_dollars-raw_tex-citations-example_lists"
                 "-implicit_figures-auto_identifiers-yaml_metadata_block")
ERROR_BODY = """<p>Tragedija, bet Jūsų puslapis neegzistuoja.</p>
<ul><li><a href="/">Grįžkite</a> į pradinį puslapį.</li></ul>
<script src="/theme/redirect.js"></script>"""
SEARCH_BODY = """<div id="search-results"></div>
<script src="theme/search.js" defer></script>"""
IMAGE_SUFFIXES = {".gif", ".jpg", ".jpeg", ".png", ".svg"}
MISSING_DOWNLOAD_WARNING = """<p class="warning"><strong>Dėmesio:</strong> {files} šiuo metu nėra. \
Senosios svetainės failai dar neperkelti.</p>
"""


def parse_page(path):
    match = re.match(r"---\n(.*?)\n---\n?(.*)", path.read_text(encoding="utf-8"), re.S)
    if not match:
        return {"title": path.stem}, path.read_text(encoding="utf-8")
    fields = (line.partition(":") for line in match[1].splitlines())
    return {key: value.strip().strip('"') for key, _, value in fields}, match[2]


def render_markdown(markdown):
    command = ["pandoc", "-f", PANDOC_FORMAT, "-t", "html5", "--wrap=none"]
    return subprocess.run(command, input=markdown, capture_output=True, text=True, check=True).stdout


def page_url(source):
    """Extensionless URL, as on the old site: DUK.md -> DUK, index.md -> ./"""
    path = source.with_suffix("")
    return "" if path == Path("index") else quote(path.as_posix())


def last_modified(source, imported_at):
    """Git date once a page is edited after the import, else the wiki date."""
    log = subprocess.run(["git", "log", "--format=%cd", "--date=format-local:%Y-%m-%d %H:%M", "--", str(source)],
                         capture_output=True, text=True, env={**os.environ, "TZ": "Europe/Vilnius"})
    commits = log.stdout.splitlines()
    return commits[0] if commits and (len(commits) > 1 or not imported_at) else imported_at


def is_external(url):
    return re.match(r"[a-z]+:|#|//", url)


def resolve_links(body, folder, root, source, missing):
    """Point .md links at pages and flag files that are not in the repository."""
    def exists(url):
        target = Path(os.path.normpath(folder / unquote(url.partition("#")[0])))
        inside = not target.is_absolute() and ".." not in target.parts
        found = inside and ((CONTENT / target).exists() or target.parts[0] == "theme" and target.exists())
        if not found:
            missing.setdefault(target.as_posix(), set()).add(source)
        return found

    def fix_image(match):
        url = html.unescape(match[1])
        if is_external(url) or exists(url):
            return match[0]
        alt = re.search(r'alt="([^"]*)"', match[0])
        label = alt[1] if alt and alt[1] else Path(unquote(url)).name
        return f'<span class="missing" title="Paveikslėlis dar neperkeltas">[{label}]</span>'

    def fix_link(match):
        url, attributes, text = html.unescape(match[1]), match[2], match[3]
        if re.match(r"https?:", url):
            return f'<a class="urllink" href="{match[1]}"{attributes}>{text}</a>'
        if is_external(url):
            return match[0]
        if not exists(url):
            return f'<span class="missing" title="Failas dar neperkeltas">{text}</span>'
        path, _, anchor = url.partition("#")
        if path.endswith(".md"):
            target = Path(os.path.normpath(folder / unquote(path)))
            url = (root + page_url(target) or "./") + (f"#{anchor}" if anchor else "")
        return f'<a href="{html.escape(url)}"{attributes}>{text}</a>'

    body = re.sub(r'<img\s[^>]*?src="([^"]*)"[^>]*>', fix_image, body)
    return re.sub(r'<a\s+href="([^"]*)"([^>]*)>(.*?)</a>', fix_link, body, flags=re.S)


def inbound_links(bodies):
    """Pages that link to each page. Sidebar links do not count."""
    inbound = {}
    for source, body in bodies.items():
        for url in re.findall(r'<a\s+href="([^"#]+\.md)["#]', body):
            target = Path(os.path.normpath(source.parent / unquote(html.unescape(url))))
            if not is_external(url) and target != source:
                inbound.setdefault(target, set()).add(source)
    return inbound


def render_inbound(sources, pages, root):
    if not sources:
        return ""
    titles = sorted((pages[source][0]["title"], root + page_url(source) or "./") for source in sources)
    items = "".join(f'<li><a href="{url}">{html.escape(title)}</a></li>' for title, url in titles)
    return f"<details><summary>Nuorodos į čia ({len(titles)})</summary><ul>{items}</ul></details>"


def pages_missing_downloads(bodies, missing):
    """Pages with a missing download, and pages that link to a File* page with one."""
    pages = {page for target, used_by in missing.items()
             if Path(target).suffix.lower() not in IMAGE_SUFFIXES for page in used_by}
    file_pages = "|".join(re.escape(page_url(Path(page))) for page in pages if page.startswith("File"))
    if file_pages:
        file_link = re.compile(rf'href="(\.\./)*({file_pages})["#]')
        pages |= {source.as_posix() for source, body in bodies.items() if file_link.search(body)}
    return pages - {"index.md"}


def download_warning(source):
    files = "šio failo" if source.name.startswith("File") else "kai kurių šio puslapio failų"
    return MISSING_DOWNLOAD_WARNING.format(files=files)


def render_sidebar(sidebar, root, current):
    body = resolve_links(sidebar, Path(), root, "_sidebar.md", {})
    body = body.replace('src="theme/', f'src="{root}theme/').replace(' class="urllink"', "")
    body = re.sub(r'<div class="suggest">\s*<p>(.*?)</p>\s*</div>', r'<p class="suggest">\1</p>', body, flags=re.S)
    current_link = f'<li><a href="{current}">'
    return body.replace(current_link, current_link.replace("<li>", '<li class="current">'), 1)


def write_page(template, source, fields, body, sidebar, root=None, inbound=""):
    name = source.with_suffix("").as_posix()
    group = source.parent.name or "Main"
    root = "../" * (len(source.parts) - 1) if root is None else root
    url = root + page_url(source) or "./"
    head = []
    if fields.get("description"):
        head.append(f'<meta name="description" content="{html.escape(fields["description"])}">')
    if fields.get("redirect"):
        target = html.escape(fields["redirect"].removesuffix(".md"))
        head.append(f'<meta http-equiv="refresh" content="0; url={target}">')
        body = f'<p>Puslapis perkeltas: <a href="{target}">{target}</a></p>'
    modified = fields.get("modified")
    output = OUTPUT / f"{name}.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(template.substitute(
        title=html.escape(fields["title"]), head="\n\t".join(head), root=root, home=root or "./",
        group=html.escape(group), group_url=(root or "./") if group == "Main" else f"{root}{quote(group)}/{quote(group)}",
        page_url=url, repository=REPOSITORY, source=quote(source.as_posix()), inbound=inbound,
        modified=f"<p>Puslapis paskutinį kartą keistas {html.escape(modified)}</p>" if modified else "", body=body, sidebar=render_sidebar(sidebar, root, url),
    ), encoding="utf-8")


def plain_text(body):
    text = re.sub(r"<script.*?</script>|<[^>]+>", " ", body, flags=re.S)
    return " ".join(html.unescape(text).split())


class PreviewHandler(SimpleHTTPRequestHandler):
    """Serve /DUK from DUK.html, as GitHub Pages does."""

    def translate_path(self, path):
        file_path = super().translate_path(path)
        page_path = f"{file_path}.html"
        return page_path if not os.path.exists(file_path) and os.path.exists(page_path) else file_path


def serve(port):
    handler = partial(PreviewHandler, directory=OUTPUT.resolve())
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Preview: http://localhost:{port}/ (Ctrl+C to stop)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def reject_symlinks():
    """A symlink would publish a file from outside the repository."""
    for folder in (CONTENT, THEME):
        for path in (folder, *folder.rglob("*")):
            if path.is_symlink():
                raise SystemExit(f"Build failed: {path} is a symlink")


def build():
    reject_symlinks()
    shutil.rmtree(OUTPUT, ignore_errors=True)
    shutil.copytree(CONTENT, OUTPUT, ignore=shutil.ignore_patterns("*.md", ".*"))
    shutil.copytree(THEME, OUTPUT / "theme", ignore=shutil.ignore_patterns("page.html", ".*"))

    template = Template((THEME / "page.html").read_text(encoding="utf-8"))
    sidebar = render_markdown((CONTENT / "_sidebar.md").read_text(encoding="utf-8"))
    sources = sorted(path.relative_to(CONTENT) for path in CONTENT.rglob("*.md") if path.name[0] != "_")
    pages = {source: parse_page(CONTENT / source) for source in sources}
    with ThreadPoolExecutor() as executor:
        bodies = dict(zip(pages, executor.map(lambda page: render_markdown(page[1]), pages.values())))
    inbound = inbound_links(bodies)

    missing, search_index = {}, []
    resolve_links(sidebar, Path(), "", "_sidebar.md", missing)
    bodies = {source: resolve_links(body, source.parent, "../" * (len(source.parts) - 1), source.as_posix(), missing)
              for source, body in bodies.items()}
    warned_pages = pages_missing_downloads(bodies, missing)
    for source, (fields, _) in pages.items():
        fields["modified"] = last_modified(CONTENT / source, fields.get("modified"))
        body = bodies[source]
        warning = download_warning(source) if source.as_posix() in warned_pages else ""
        root = "../" * (len(source.parts) - 1)
        write_page(template, source, fields, warning + body, sidebar,
                   inbound=render_inbound(inbound.get(source), pages, root))
        if "redirect" not in fields:
            search_index.append({"title": fields["title"], "url": page_url(source) or "./", "text": plain_text(body)})

    write_page(template, Path("search.md"), {"title": "Paieška"}, SEARCH_BODY, sidebar)
    write_page(template, Path("404.md"), {"title": "Puslapis neegzistuoja"}, ERROR_BODY, sidebar, root="/")
    for group in {source.parent.name for source in sources} - {""}:
        write_page(template, Path(group, "index.md"), {"title": group, "redirect": f"{group}.md"}, "", sidebar)
    (OUTPUT / "search.json").write_text(json.dumps(search_index, ensure_ascii=False), encoding="utf-8")

    broken_pages = [target for target in missing if target.endswith(".md")]
    for target, used_by in sorted(missing.items()):
        level = "error" if target in broken_pages else "warning"
        prefix = f"::{level}::" if os.environ.get("GITHUB_ACTIONS") else f"{level}: "
        print(f"{prefix}missing file content/{target} (used by {', '.join(sorted(used_by))})")
    if broken_pages:
        raise SystemExit(f"Build failed: {len(broken_pages)} links to pages that do not exist")
    print(f"Built {len(sources)} pages into {OUTPUT}/")



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true", help="preview the site after the build")
    parser.add_argument("--port", type=int, default=8000)
    arguments = parser.parse_args()
    build()
    if arguments.serve:
        serve(arguments.port)


if __name__ == "__main__":
    main()
