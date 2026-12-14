# oriel9p.github.io

Personal academic website of Oriel Perets, built with [Jekyll](https://jekyllrb.com) and the [Academic Pages](https://github.com/academicpages/academicpages.github.io) template, hosted on GitHub Pages.

- `_pages/about.md` – home page (bio, news, selected publications, ProtSnake mini game)
- `_publications/` – one Markdown file per paper, listed on `/publications/`
- `_includes/protsnake.html` – the in-browser snake game
- `_config.yml` – site metadata and author profile

## Local development

```bash
docker run --rm -v "$PWD":/srv/jekyll -p 4000:4000 jekyll/jekyll:4.2.2 jekyll serve
```
