---
title: Contributing to this website
section: Contribute
order: 2
desc: How the Copper website and wiki are built, and how to edit a page.
---
We are happy to take help with the website and wiki.

## How the site is made

The site is plain HTML, CSS and a little JavaScript. There is no framework and no build service. Wiki pages are written in Markdown inside the `content` folder and turned into HTML by a small script.

```
content/        Markdown source of every wiki page
tools/build.py  Generates the wiki pages from content/
wiki/           Generated HTML, committed to the repository
index.html      The home page
style.css       All styles
```

## Edit a page

1. Fork [CopperLauncher/Website](https://github.com/CopperLauncher/Website).
2. Edit a file in `content`. The top of each file has a title, a section, an order and a one-line description.
3. Run the build:

```
pip install markdown
python tools/build.py
```

4. Open `wiki/index.html` in a browser and check your page.
5. Commit both the `content` change and the generated `wiki` files, then open a pull request.

## Rules

- Do not make promises about features that are not released.
- Do not spread wrong information. Say when you are not sure.
- Wiki pages use links relative to the wiki folder, for example `faq/renderers.html`. Do not use full site paths.
- Do not edit the generated files in `wiki/` by hand, edit `content` instead.
