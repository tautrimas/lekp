# lekp

[![Join the chat at https://gitter.im/lekp-community/community](https://badges.gitter.im/lekp-community/community.svg)](https://gitter.im/lekp-community/community?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge&utm_content=badge)

Lithuanian ergonomic keyboard layout project: source of <https://lekp.info>.

## Editing

Pages are Markdown files in `content/`. The menu is `content/_sidebar.md`. A merge to `master` builds and publishes the site.

- Link to pages with their file name: `[D.U.K.](DUK.md)`.
- Put images in `content/images/` and downloads in `content/uploads/`.

## Building locally

Needs Python 3 and [pandoc](https://pandoc.org).

```bash
python3 build.py --serve
```

Then open <http://localhost:8000/>. After an edit, run the command again.

## Licenses

Code: MIT. Page text: [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Theme: [DropShadow](https://github.com/Nepherim/DropShadow) by David Gilbert.
