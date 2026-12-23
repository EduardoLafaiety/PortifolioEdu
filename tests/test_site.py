import ast
from xml.etree import ElementTree

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

from app.content import EMAIL, GITHUB, LINKEDIN
from app.main import app

client = TestClient(app)


@pytest.mark.parametrize("path,language,role", [
    ("/", "pt-BR", "Engenheiro de Software & Inteligência Artificial"),
    ("/en", "en", "Software & Artificial Intelligence Engineer"),
])
def test_page(path, language, role):
    response = client.get(path)
    assert response.status_code == 200
    assert response.headers["content-language"] == language
    doc = BeautifulSoup(response.text, "html.parser")
    assert doc.html["lang"] == language
    assert role in doc.title.text
    assert doc.select_one('meta[name="description"]')["content"]
    assert doc.select_one('meta[property="og:image"]')["content"].endswith("share.png")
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
    assert "UNIP" in doc.select_one("#view #formacao").text
    credentials = doc.select("#view #formacao .credential")
    assert [entry.select_one("time")["datetime"] for entry in credentials] == [
        "2026-12", "2026-01"
    ]
    assert credentials[0].select_one(".credential-link")["href"].startswith(
        "https://academy.claude.com/verify/"
    )
    assert "Alura" in credentials[1].get_text()
    assert "ColAI" in doc.select_one("#view .initiative").text


def test_editor_is_python():
    doc = BeautifulSoup(client.get("/").text, "html.parser")
    editor = doc.select_one("#view .editor")
    for select in editor.select("select"):
        select.decompose()
    code = "\n".join(line.get_text().strip() for line in editor.select(".line"))
    data = ast.literal_eval(ast.parse(code).body[0].value)
    assert data == dict(name="Eduardo Lopes", role="Software & AI Engineer",
                        language="português", color="#ff762c", theme="dark")


def test_local_assets():
    doc = BeautifulSoup(client.get("/").text, "html.parser")
    paths = {node["src"] for node in doc.select("[src]")}
    paths.update(node["href"] for node in doc.select('link[href^="/static/"]'))
    paths.update(["/static/images/share.png", "/static/images/mesh.png",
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
    assert len(root.findall("{*}url")) == 2


def test_health_and_not_found():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/inexistente").status_code == 404
