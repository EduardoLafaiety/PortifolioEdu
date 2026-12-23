import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .content import ACCENT, content

ROOT = Path(__file__).resolve().parent
SITE_URL = os.getenv("SITE_URL", "").rstrip("/")
app = FastAPI(title="Eduardo Lopes", docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
templates = Jinja2Templates(directory=ROOT / "templates")
pages = {lang: content(lang) for lang in ("pt", "en")}


def base_url(request: Request) -> str:
    return SITE_URL or str(request.base_url).rstrip("/")


@app.get("/", response_class=HTMLResponse)
@app.get("/en", response_class=HTMLResponse)
async def home(request: Request):
    lang = "en" if request.url.path.endswith("/en") else "pt"
    return templates.TemplateResponse(
        request=request, name="index.html",
        context={"p": pages[lang], "alternate": pages["pt" if lang == "en" else "en"],
                 "accent": ACCENT, "base": base_url(request)},
        headers={"Content-Language": "pt-BR" if lang == "pt" else "en",
                 "X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin"},
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/robots.txt", response_class=PlainTextResponse)
async def robots(request: Request):
    return f"User-agent: *\nAllow: /\nSitemap: {base_url(request)}/sitemap.xml\n"


@app.get("/sitemap.xml")
async def sitemap(request: Request):
    from xml.sax.saxutils import escape

    url = escape(base_url(request))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
           f'<url><loc>{url}/</loc></url><url><loc>{url}/en</loc></url></urlset>')
    return Response(xml, media_type="application/xml")
