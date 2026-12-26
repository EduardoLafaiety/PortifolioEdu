import ast
import json
import struct
from xml.etree import ElementTree

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

from app.content import EMAIL, GITHUB, LINKEDIN
from app.export_static import PAGE_PATHS, export_site
from app.main import app

client = TestClient(app)


@pytest.mark.parametrize("path,language,role", [
    ("/", "pt-BR", "Engenheiro de Software & Inteligência Artificial"),
    ("/en", "en", "Software & Artificial Intelligence Engineer"),
    ("/es", "es", "Ingeniero de Software e Inteligencia Artificial"),
])
def test_page(path, language, role):
    response = client.get(path)
    assert response.status_code == 200
    assert response.headers["content-language"] == language
    doc = BeautifulSoup(response.text, "html.parser")
    assert doc.html["lang"] == language
    assert doc.title.text == "Eduardo Lopes"
    assert doc.select_one('meta[property="og:title"]')["content"] == "Eduardo Lopes"
    assert doc.select_one("#view .role").text == role
    assert doc.select_one('meta[name="description"]')["content"]
    share_image = doc.select_one('meta[property="og:image"]')["content"]
    assert share_image.endswith("/static/images/share-portfolio.png")
    assert doc.select_one('meta[name="twitter:image"]')["content"] == share_image
    image = client.get("/static/images/share-portfolio.png")
    assert image.status_code == 200
    assert image.headers["content-type"] == "image/png"
    dimensions = tuple(int(doc.select_one(f'meta[property="og:image:{axis}"]')["content"])
                       for axis in ("width", "height"))
    assert struct.unpack(">II", image.content[16:24]) == dimensions
    assert doc.select_one('link[rel="canonical"]')["href"].endswith(path)
    assert doc.select_one("#view h1").text.startswith("Eduardo Lopes")
    skill_tags = doc.select("#view #habilidades .tags li")
    assert skill_tags
    for tag in skill_tags:
        assert tag.get_text(strip=True)
        icon = tag.select_one('svg[aria-hidden="true"] use')
        assert icon and doc.select_one(f'symbol[id="{icon["href"][1:]}"]')
    links = doc.select("#view nav a")
    assert len(links) == 7
    for link in links:
        assert doc.select_one("#view " + link["href"])
    for contact in [GITHUB, LINKEDIN, "mailto:" + EMAIL]:
        assert doc.select_one(f'#view #contato a[href="{contact}"]')
    assert [heading.get_text(strip=True) for heading in doc.select("#view .project h3")] == [
        "Basketball Practice"
    ]
    assert doc.select_one("#view #formacao .education-card .subtitle").text == "Universidade Paulista"
    assert doc.select_one('#view #formacao .education-card img[alt="UNIP"]')
    credentials = doc.select("#view #formacao .credential")
    assert [entry.select_one("time")["datetime"] for entry in credentials] == [
        "2026-12", "2026-01"
    ]
    assert not doc.select("#view #formacao .credential a")
    assert "Alura" in credentials[1].get_text()
    assert "ColAI" in doc.select_one("#view .initiative").text
    status = {
        "pt-BR": "Aberto a Novas Oportunidades",
        "en": "Open to New Opportunities",
        "es": "Abierto a Nuevas Oportunidades",
    }
    assert doc.select_one("#view .opportunity-status").get_text(strip=True) == status[language]
    assert doc.select_one("#view .pixel-avatar[data-view] img")
    logos = doc.select("#view [data-logo-spin]")
    assert len(logos) == 6
    assert {logo.select_one("img")["alt"] for logo in logos} == {
        "Djali Mentoria", "Gerando Falcões", "Basketball Practice", "UNIP", "Anthropic", "Alura"
    }
    assert [option["value"] for option in doc.select("#view header select option")] == ["pt", "en", "es"]
    assert len(doc.select("template[data-translation]")) == 2


@pytest.mark.parametrize("path,language,rgb", [
    ("/", "português", "desligado"),
    ("/en", "english", "off"),
    ("/es", "español", "apagado"),
])
def test_editor_is_python(path, language, rgb):
    doc = BeautifulSoup(client.get(path).text, "html.parser")
    editor = doc.select_one("#view .editor")
    for select in editor.select("select"):
        select.decompose()
    code = "\n".join(line.get_text().strip() for line in editor.select(".line"))
    data = ast.literal_eval(ast.parse(code).body[0].value)
    assert data == dict(name="Eduardo Lopes", role="Software & AI Engineer",
                        language=language, color="#ff762c", theme="dracula", rgb=rgb)


def test_local_assets():
    doc = BeautifulSoup(client.get("/").text, "html.parser")
    paths = {node["src"] for node in doc.select("[src]")}
    paths.update(node["href"] for node in doc.select('link[href^="/static/"]'))
    paths.update(["/static/images/share-portfolio.png", "/static/images/mesh.png",
                  "/static/fonts/jetbrains-mono.woff2"])
    for path in paths:
        result = client.get(path)
        assert result.status_code == 200, path
        assert result.content
    assert client.get("/static/missing.png").status_code == 404


def test_discovery():
    assert "sitemap.xml" in client.get("/robots.txt").text
    sitemap = client.get("/sitemap.xml")
    assert sitemap.headers["content-type"].startswith("application/xml")
    root = ElementTree.fromstring(sitemap.content)
    assert len(root.findall("{*}url")) == 3


def test_static_language_routes(tmp_path):
    base = "https://example.com/PortifolioEdu"
    export_site(base, tmp_path)
    expected_links = {"pt-BR": base + "/", "en": base + "/en/", "es": base + "/es/"}
    for lang, path in PAGE_PATHS.items():
        page = tmp_path / path.strip("/") / "index.html"
        doc = BeautifulSoup(page.read_text(encoding="utf-8"), "html.parser")
        assert doc.select_one('link[rel="canonical"]')["href"] == base + path
        assert json.loads(doc.html["data-page-paths"]) == PAGE_PATHS
        assert doc.html["data-site-path"] == "/PortifolioEdu"
        for locale, url in expected_links.items():
            assert doc.select_one(f'link[hreflang="{locale}"]')["href"] == url
        alternatives = {template["data-translation"] for template in doc.select("template[data-translation]")}
        assert alternatives == set(PAGE_PATHS) - {lang}


def test_health_and_not_found():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/inexistente").status_code == 404
