# Cédric Prezelin · Résumé

The French résumé opens at the site root and the English version at `en/`. Each page links to an A4 PDF in the same language.

## Edit and preview

Edit `content/fr.toml`, `content/en.toml`, and the shared contact details in `content/contact.toml`. The two pages share `template.html` and `style.css`, including the print styles. Add an optional `technologies` array to an experience; for consulting work, use `[[experience.missions]]` entries with a `name`, an optional `description` string, and a `technologies` array.

Build with Python 3.11+ and Chrome or Chromium installed.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [French](http://127.0.0.1:8000/) or [English](http://127.0.0.1:8000/en/). If the executable has a different name, pass it with `--chrome`. If your environment prevents Chrome’s sandbox from starting, pass `--no-sandbox` to build these local files.

## Publish on GitHub Pages

In the public GitHub repository, select **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow builds the HTML and both PDFs and deploys them on updates to `main`. You can also run it from the Actions tab. The default project URL is `https://<owner>.github.io/resume/` for a repository named `resume`.
