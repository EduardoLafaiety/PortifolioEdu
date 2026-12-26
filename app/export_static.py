import argparse
import os
from pathlib import Path
from shutil import copytree
from urllib.parse import urlsplit
from xml.etree import ElementTree

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .content import ACCENT, content

ROOT = Path(__file__).resolve().parent
PAGE_PATHS = {"pt": "/", "en": "/en/", "es": "/es/"}


def export_site(base_url, output):
    base_url = base_url.rstrip("/")
    site_path = urlsplit(base_url).path
    template = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=select_autoescape(),
    ).get_template("index.html")
    pages = {lang: content(lang) for lang in PAGE_PATHS}
    sitemap = ElementTree.Element(
        "urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    )

    for lang, path in PAGE_PATHS.items():
        directory = output / path.strip("/")
        directory.mkdir(parents=True, exist_ok=True)
        html = template.render(
            p=pages[lang],
            alternates=[page for code, page in pages.items() if code != lang],
            accent=ACCENT,
            base=base_url,
            site_path=site_path,
            page_paths=PAGE_PATHS,
        )
        (directory / "index.html").write_text(html, encoding="utf-8")
        url = ElementTree.SubElement(sitemap, "url")
        ElementTree.SubElement(url, "loc").text = base_url + path

    copytree(ROOT / "static", output / "static", dirs_exist_ok=True)
    ElementTree.ElementTree(sitemap).write(
        output / "sitemap.xml", encoding="utf-8", xml_declaration=True
    )
    (output / "robots.txt").write_text(
        f"User-agent: *\nAllow: {site_path}/\nSitemap: {base_url}/sitemap.xml\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--base-url", default=os.environ.get("RENDER_EXTERNAL_URL"),
        required=not os.environ.get("RENDER_EXTERNAL_URL"),
    )
    parser.add_argument("--output", type=Path, default=Path("dist"))
    args = parser.parse_args()
    export_site(args.base_url, args.output)
