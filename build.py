"""Render both résumé pages and export their A4 PDFs."""
import argparse
from html import escape
from pathlib import Path
import shutil
from string import Template
import subprocess
from tempfile import TemporaryDirectory
import tomllib

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def read_content(name):
    with (ROOT / "content" / f"{name}.toml").open("rb") as source:
        return tomllib.load(source)


def render_technologies(technologies, label):
    if not technologies:
        return ""
    return (
        f'<p class="technologies"><strong>{escape(label)}:</strong> '
        f'{" · ".join(f"<span>{escape(technology)}</span>" for technology in technologies)}</p>'
    )


def render_experience(jobs, technologies_label):
    sections = []
    for job in jobs:
        description = [
            f"<p>{escape(paragraph)}</p>" for paragraph in job.get("description", [])
        ]
        if "link" in job:
            description.append(
                f'<p><a href="{escape(job["link"])}">{escape(job["link_label"])}</a></p>'
            )
        if "highlights" in job:
            items = "".join(f"<li>{escape(item)}</li>" for item in job["highlights"])
            description.append(f"<ul>{items}</ul>")
        technologies = render_technologies(job.get("technologies", []), technologies_label)
        missions = "".join(
            render_technologies(mission.get("technologies", []), mission["name"])
            + (f"<p>{escape(mission['description'])}</p>" if mission.get("description") else "")
            for mission in job.get("missions", [])
        )
        sections.append(
            f"""<article class="job">
          <h3>{escape(job["role"])}</h3>
          <p class="organization">{escape(job["company"])}</p>
          <p class="metadata">{escape(job["period"])} · {escape(job["context"])}</p>
          <div class="job-description">
            {"".join(description)}
            {technologies}{missions}
          </div>
        </article>"""
        )
    return "\n        ".join(sections)


def render_definitions(entries):
    return "".join(
        f'<dt>{escape(entry["name"])}</dt><dd>{escape(entry["detail"])}</dd>'
        for entry in entries
    )


def render_education(entries):
    return "\n".join(
        f"""<div class="education">
            <h3>{escape(entry["name"])}</h3>
            <p>{escape(entry["school"])}</p>
            <p class="metadata">{escape(entry["period"])}</p>
          </div>"""
        for entry in entries
    )


def render_page(template, lang, contact):
    content = read_content(lang)
    summary = content.pop("summary").strip()
    root = "./" if lang == "fr" else "../"
    pdf_name = f"cedric-prezelin-{lang}.pdf"
    fields = {
        key: escape(value)
        for key, value in (content | contact).items()
        if isinstance(value, str)
    }
    return template.substitute(
        fields,
        description=escape(" ".join(summary.split())),
        summary="\n        ".join(f"<p>{escape(paragraph)}</p>" for paragraph in summary.split("\n\n")),
        lang=lang,
        root=root,
        fr_url=root,
        en_url=f"{root}en/",
        fr_current=' aria-current="page"' if lang == "fr" else "",
        en_current=' aria-current="page"' if lang == "en" else "",
        phone_href=escape(contact["phone"].replace(" ", "")),
        pdf_url=f"{root}{pdf_name}",
        experience=render_experience(content["experience"], content["technologies_label"]),
        skills=render_definitions(content["skills"]),
        education=render_education(content["education"]),
        languages=render_definitions(content["languages"]),
        interests=escape(" · ".join(content["interests"])),
    )


def export_pdf(chrome, no_sandbox, page, pdf):
    with TemporaryDirectory(prefix="resume-chrome-") as profile:
        command = [
            chrome,
            "--headless",
            f"--user-data-dir={profile}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}",
            page.as_uri(),
        ]
        if no_sandbox:
            command.insert(1, "--no-sandbox")
        result = subprocess.run(command, capture_output=True, text=True, timeout=60)
        if result.returncode or not pdf.is_file() or pdf.stat().st_size == 0:
            raise RuntimeError(f"Could not export {pdf.name}\n{result.stderr}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", default="google-chrome", help="Chrome or Chromium executable")
    parser.add_argument(
        "--no-sandbox", action="store_true", help="Disable the browser sandbox for local PDF rendering"
    )
    args = parser.parse_args()
    chrome = shutil.which(args.chrome)
    if not chrome:
        parser.error(f"{args.chrome!r} was not found. Pass --chrome with a Chrome or Chromium executable.")

    template = Template((ROOT / "template.html").read_text(encoding="utf-8"))
    contact = read_content("contact")
    (DIST / "en").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "style.css", DIST / "style.css")

    for lang, page in (("fr", DIST / "index.html"), ("en", DIST / "en" / "index.html")):
        page.write_text(render_page(template, lang, contact), encoding="utf-8")
        pdf = DIST / f"cedric-prezelin-{lang}.pdf"
        pdf.unlink(missing_ok=True)
        export_pdf(chrome, args.no_sandbox, page, pdf)
        print(f"Built {page.relative_to(DIST)} and {pdf.name}")


if __name__ == "__main__":
    main()
