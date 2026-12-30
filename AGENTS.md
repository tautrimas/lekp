# LEKP website

Static site for https://lekp.info, hosted on GitHub Pages (`tautrimas/lekp`).

- `content/` - pages in pandoc Markdown. This is the source of truth. `content/X.md` is served as `/X`, the same address as on the old PmWiki site.
- `build.py` - renders `content/` and `theme/` into `_site/`. Needs only pandoc and the Python standard library. `python3 build.py --serve` previews at http://localhost:8000/.
- `theme/style.css` - stock PmWiki DropShadow skin, do not edit. Changes go in `theme/lekp.css`.
- `.github/workflows/pages.yaml` - builds pull requests, deploys `master`.
- `tools/convert_pmwiki.py` - one-off import from PmWiki `wiki.d`. Do not run it again over edited pages.

## Migration background

- This project moved lekp.info from PmWiki to GitHub Pages.
- `tools/convert_pmwiki.py` reads the raw `data/wiki.d` files, because the old site is offline.
- PmWiki syntax rules: https://www.pmwiki.org/wiki/PmWiki/TextFormattingRules

## Rules

- Never put email addresses in this public repository: not in pages, images, docs or commit metadata.
- Never commit `data/`. The PmWiki files contain password hashes and editor IP addresses.
- `master` accepts only pull requests with a passing `build` check. The build fails on a link to a page that does not exist.
- The build only warns about other missing files (images, downloads) and shows them as plain text. Add the file at the printed path to fix the link.
- The footer date is the `modified` field until a page has a second commit, then the date of its last commit.
- Commit with the GitHub noreply address, never a real one.
- Keep personal setup (SSH hosts, accounts, local paths) out of this repository. It belongs in the untracked `HANDOFF.md`.

## TODO: missing files

These files of the old site are lost for now. Put each one at its path and the link works again. The old host is offline. The Wayback Machine blocks scripts, so save files from it in a browser.

- [ ] `content/downloads/keyboardcompare.zip` - used by `QwertyĄžertyLekp.md`
- [ ] `content/downloads/tekstas2.rar` - used by `QwertyĄžertyLekp.md`
- [ ] `content/images/LEKPskydelis.gif` - used by `Viešinti.md`
- [ ] `content/images/avatar.jpg` - used by `Kontaktai.md`
- [ ] `content/images/baltic+.jpg` - used by `Išdėstymai.md`
- [ ] `content/images/lekpa.png` - used by `Išdėstymai.md`
- [ ] `content/images/palyg.gif` - used by `QwertyĄžertyLekp.md`
- [ ] `content/uploads/Main/Baltic_1.1.zip` - used by `FileBaltic.md`
- [ ] `content/uploads/Main/Baltic_vista_1.0.zip` - used by `FileBalticVista.md`
- [ ] `content/uploads/Main/LEKP_1.1.zip` - used by `FileLekp.md`
- [ ] `content/uploads/Main/LEKP_TypeFaster_1.0.zip` - used by `FilePamokosTypeFaster.md`
- [ ] `content/uploads/Main/LEKP_mac-1.0.2.zip` - used by `MacOSX.md`
- [ ] `content/uploads/Main/LEKP_vista_1.1.zip` - used by `FileLekpVista.md`
- [ ] `content/uploads/Main/LEKPa_1.1.zip` - used by `FileLekpa.md`
- [ ] `content/uploads/Main/LEKPa_KTouch_2.0.0.tar.bz2` - used by `FilePamokosKTouch.md`
- [ ] `content/uploads/Main/LEKPa_scenarijus_1.0_BETA.zip` - used by `Windows.md`
- [ ] `content/uploads/Main/LEKPa_vista_1.1.zip` - used by `FileLekpaVista.md`
- [ ] `content/uploads/Main/Lietklavtikr-ergo.zip` - used by `LithuanianErgonomic.md`
- [ ] `content/uploads/Main/Normal.dot` - used by `Windows.md`
- [ ] `content/uploads/Main/Normal.dotm` - used by `Windows.md`
- [ ] `content/uploads/Main/SpausdBaltic.zip` - used by `Spausdinimui.md`
- [ ] `content/uploads/Main/SpausdLEKP.zip` - used by `Spausdinimui.md`
- [ ] `content/uploads/Main/SpausdLEKPa.zip` - used by `Spausdinimui.md`
- [ ] `content/uploads/Main/ergoklaviatura.gif` - used by `LithuanianErgonomic.md`
- [ ] `content/uploads/Main/lekp` - used by `FileLekpLinux.md`
- [ ] `content/uploads/Main/lst.gif` - used by `LietuviškaStandartinėKlaviatūra.md`
- [ ] `content/uploads/Main/lt` - used by `FileLtLinux.md`
- [ ] `content/uploads/Main/qwerty_monument.jpg` - used by `QWERTY.md`
- [ ] `content/uploads/News/rssfeed112.png` - used by `News/News.md`

Also replace `content/images/lekp.png` if the original is found. The current file is a crop from a screenshot.
