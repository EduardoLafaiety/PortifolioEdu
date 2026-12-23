# Eduardo Lopes

Portfólio em português e inglês, renderizado com FastAPI e Jinja2. O CSS do Tailwind já está compilado. O navegador carrega as fontes, os ícones, a fotografia e as capturas de tela do próprio projeto.

## Executar com Docker

Na pasta que contém o Dockerfile, execute os comandos abaixo.

```sh
docker build -t portfolio-eduardo .
docker run --rm -p 127.0.0.1:8000:8000 portfolio-eduardo
```

Abra [a página inicial](http://127.0.0.1:8000/) ou [a versão em inglês](http://127.0.0.1:8000/en). Use Ctrl+C para encerrar. O contêiner usa Python 3.12 e um usuário sem privilégios.

## Executar com Python 3.12

No Windows com PowerShell, use um ambiente virtual.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

No macOS ou Linux, use os comandos equivalentes.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m uvicorn app.main:app --reload
```

Para executar apenas o servidor, instale `requirements.txt`. A versão de desenvolvimento inclui o Pytest e as dependências usadas para inspecionar as respostas HTML.

## Testar

Execute na raiz do projeto com o ambiente virtual ativo.

```sh
python -m pytest -q
```

No PowerShell também é possível chamar `.\.venv\Scripts\python.exe -m pytest -q` sem ativar o ambiente. Os testes conferem a navegação, o conteúdo bilíngue, o código Python exibido, os contatos, os recursos locais, o sitemap e as rotas de saúde e de erro.

Para validar as interações, altere os três valores no editor e recarregue a página. O site deve manter a cor, o idioma e o tema. Teste também os botões de cópia, a ampliação da foto e as galerias dos projetos. No visualizador, use as setas para percorrer as imagens e Esc para sair. A cópia usa a área de transferência quando disponível e oferece uma alternativa em navegadores com restrições.

## Atualizar conteúdo e aparência

| Arquivo | Finalidade |
| --- | --- |
| `app/content.py` | Dados pessoais, contatos, histórico, habilidades, projetos, formação e textos em pares português e inglês |
| `app/main.py` | Rotas, diretórios e metadados de publicação |
| `app/templates/index.html` | Cabeçalho HTML, SEO e dados estruturados |
| `app/templates/page.html` | Navegação, seções e rótulos de interface |
| `app/templates/editor.html` | Estrutura do componente developer.py |
| `app/templates/icons.html` | Símbolos SVG locais |
| `app/static/preferences.js` | Preferências locais e contraste das cores |
| `app/static/site.js` | Interações, idioma, teclado e galerias |
| `app/static/images/` | Foto original, composição de compartilhamento, trama de pontos e imagens dos projetos |
| `styles/site.css` | Estilos de origem do Tailwind CSS |

Cada item de galeria em `content.py` associa o nome de um arquivo WebP sem a extensão ao texto alternativo nos dois idiomas. A foto original está em `eduardo.png`. O recorte circular é feito no CSS. Para mudar o cartão de compartilhamento, substitua `share.png` por uma imagem de 1200 × 630 pixels.

Para editar os estilos ou adicionar classes Tailwind aos templates, use Node.js 22 ou superior e execute na raiz do projeto.

```sh
npm ci
npm run build
```

Inclua o arquivo atualizado `app/static/site.css` na publicação. O Dockerfile utiliza o CSS compilado que acompanha o código.

## Publicação

O [GitHub Pages](https://eduardolafaiety.github.io/PortifolioEdu/) publica a versão estática a cada atualização da branch `main`. Use **GitHub Actions** como fonte em **Settings → Pages**.

O arquivo `render.yaml` define um **Static Site** gratuito no Render. Para ativá-lo, conecte este repositório em **New → Blueprint**. A publicação usa a branch `main`, gera os arquivos com `python -m app.export_static` e serve o diretório `dist`.

Os dois serviços geram as páginas em português e inglês a partir dos mesmos templates. Para gerar uma cópia estática local, execute `python -m app.export_static --base-url http://localhost:8000` e sirva `dist` com `python -m http.server 8000 --directory dist`.

### Publicação com FastAPI

1. Hospede o projeto em um serviço com suporte a contêineres Linux ou Python ASGI. Use a raiz do projeto como contexto da imagem.
2. Defina `SITE_URL` com a origem pública completa em HTTPS, sem barra final. Esse valor gera links canônicos, referências de idioma, a URL da imagem de compartilhamento e o sitemap. Em desenvolvimento, a aplicação usa a origem da requisição.
3. O contêiner escuta em `PORT`, com valor padrão 8000. Se o serviço executar o aplicativo Python diretamente, use `python -m uvicorn app.main:app --host 0.0.0.0 --port 8000` e ajuste a porta ao serviço.
4. Configure a verificação de saúde em `/health`. Confira `/`, `/en`, `/robots.txt`, `/sitemap.xml` e `/static/images/share.png` no domínio publicado.

As preferências ficam no armazenamento local do navegador. O projeto dispensa banco de dados, tokens e serviços externos de análise.

## Origem dos materiais

- A foto foi fornecida para este projeto. A formação na UNIP e os dados de contato seguem as informações do titular.
- O [currículo público](https://github.com/EduardoLafaiety/Portifolio/blob/main/assets/eduardo-lopes.pdf) documenta o cargo, o período e as atividades na Djali. O acesso ao [LinkedIn](https://www.linkedin.com/in/eduardolafaietylopes/) exigiu autenticação.
- A galeria do [Basketball Practice](https://basketballpractice.com.br/) usa as [capturas publicadas pelo autor](https://github.com/EduardoLafaiety/Portifolio/tree/main/assets/projects). A galeria do [FinTrack](https://github.com/EduardoLafaiety/FinTrack/tree/main/FinTrack) usa as [telas de demonstração](https://github.com/EduardoLafaiety/FinTrack/tree/main/FinTrack/docs/screenshots/desktop) do repositório.
- A estrutura de interação tem como referência o [portfólio de Yasmin Inturn](https://yasminii.netlify.app/#/). A paleta parte da identidade do Basketball Practice.
- As licenças de Manrope, JetBrains Mono, Lucide e Simple Icons estão em `licenses/`. As marcas exibidas pertencem aos respectivos titulares.
