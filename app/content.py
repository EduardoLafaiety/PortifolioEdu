"""Conteúdo do portfólio em português, inglês e espanhol."""

from .translations import SPANISH

NAME = "Eduardo Lopes"
EMAIL = "deveducontato@gmail.com"
GITHUB = "https://github.com/EduardoLafaiety"
LINKEDIN = "https://www.linkedin.com/in/eduardolafaietylopes/"
ACCENT = "#ff762c"
LANGUAGES = {"pt": "pt-BR", "en": "en", "es": "es"}


def content(lang: str) -> dict:
    def tr(pt, en):
        if lang == "pt":
            return pt
        if lang == "es":
            return SPANISH.get(en, en)
        return en

    portfolio = {
        "lang": lang,
        "locale": LANGUAGES[lang],
        "translations": SPANISH,
        "name": NAME,
        "email": EMAIL,
        "github": GITHUB,
        "linkedin": LINKEDIN,
        "socials": [("github", "GitHub", GITHUB), ("linkedin", "LinkedIn", LINKEDIN)],
        "nav": {
            "inicio": tr("Início", "Home"), "sobre": tr("Sobre", "About"),
            "experiencia": tr("Experiência", "Experience"),
            "habilidades": tr("Habilidades", "Skills"), "projetos": tr("Projetos", "Projects"),
            "formacao": tr("Formação", "Education"), "contato": tr("Contato", "Contact"),
        },
        "role": tr("Engenheiro de Software & Inteligência Artificial",
                   "Software & Artificial Intelligence Engineer"),
        "intro": tr("Desenvolvo APIs e sistemas back-end com Python, com foco na integração de inteligência artificial em produtos digitais. Exploro LLMs, RAG e agentes de IA para automatizar tarefas e conectar aplicações a bases de conhecimento.",
                    "I build APIs and back-end systems with Python, focusing on integrating artificial intelligence into digital products. I explore LLMs, RAG and AI agents to automate tasks and connect applications to knowledge bases."),
        "about": [
            tr("Atuo com engenharia de software aplicada à inteligência artificial. Desenvolvo APIs e trabalho com modelagem de dados utilizando Python, FastAPI e SQL Server. Também utilizo Git, GitHub, Docker e testes automatizados no desenvolvimento dos meus projetos.",
               "I work at the intersection of software engineering and AI. I develop APIs and model data using Python, FastAPI and SQL Server. I also use Git, GitHub, Docker and automated tests in my projects."),
            tr("Na área de IA generativa, estudo a integração de LLMs, RAG e agentes de IA em aplicações, com foco na automação de tarefas e na consulta a bases de conhecimento.",
               "In generative AI, I study how to integrate LLMs, RAG and AI agents into applications to automate tasks and search knowledge bases."),
            tr("Participei do ColAI, uma iniciativa da Gerando Falcões em parceria com a Microsoft, voltada à inteligência artificial e ao desenvolvimento de produtos.",
               "I took part in ColAI, a joint initiative by Gerando Falcões and Microsoft focused on artificial intelligence and product development."),
            tr("Integrei a primeira equipe de desenvolvimento da Djali Mentoria, onde trabalhei com Python, Django e Google Cloud.",
               "I joined the first development team at Djali Mentoria, where I worked with Python, Django and Google Cloud."),
            tr("Também desenvolvi o Basketball Practice, uma plataforma por assinatura para planejar e registrar treinos de basquete. O projeto me proporcionou experiência com desenvolvimento de APIs, integração de pagamentos e evolução de um produto em produção.",
               "I also built Basketball Practice, a subscription platform for planning and logging basketball workouts. This gave me experience building APIs, integrating payments and improving a live product."),
        ],
        "job": {
            "company": "Djali Mentoria",
            "role": tr("Desenvolvedor de software freelancer", "Freelance software developer"),
            "period": tr("Out – Dez 2026", "Oct – Dec 2026"),
            "points": [
                tr("Integrei a primeira equipe de desenvolvimento da Djali Mentoria, participando da construção da plataforma e da evolução de suas funcionalidades para apoiar a experiência de mentoria.",
                   "I joined Djali Mentoria’s first development team, contributing to the platform and the evolution of features supporting the mentoring experience."),
                tr("Desenvolvi funcionalidades de back-end com Python e Django, conectando as regras da aplicação às necessidades do produto e à experiência dos usuários.",
                   "I developed back-end features with Python and Django, connecting application logic to product needs and the user experience."),
                tr("Criei interfaces com HTML, CSS e Tailwind CSS, trabalhando na apresentação das informações e na integração entre as telas e as funcionalidades da plataforma.",
                   "I built interfaces with HTML, CSS and Tailwind CSS, working on information presentation and connecting screens to platform features."),
                tr("Trabalhei com serviços do Google Cloud e utilizei Git e GitHub no versionamento do código e na colaboração com a equipe ao longo do desenvolvimento.",
                   "I worked with Google Cloud services and used Git and GitHub for version control and team collaboration throughout development."),
            ],
            "stack": ["Python", "Django", "HTML", "CSS", "Tailwind CSS", "Google Cloud", "Git", "GitHub"],
        },
        "initiative": {
            "title": "ColAI", "partners": "Gerando Falcões & Microsoft",
            "stack": [
                "Microsoft 365", "PowerPoint", "Power BI", "Microsoft Fabric", "Word", "Excel",
                "Minecraft Education", tr("Inteligência Artificial", "Artificial Intelligence"),
                tr("Desenvolvimento De Produtos", "Product Development"),
                tr("Metodologia Ágil", "Agile Methodology"),
            ],
            "text": tr("Participei do ColAI para aprender a aplicar inteligência artificial no desenvolvimento de produtos tecnológicos.",
                       "I joined ColAI to learn how to apply artificial intelligence to the development of technology products."),
            "points": [
                tr("Aprendi a utilizar ferramentas do ecossistema Microsoft, incluindo Microsoft 365, PowerPoint, Power BI, Microsoft Fabric, Word e Excel, em atividades voltadas ao desenvolvimento de produtos.",
                   "I learned to use Microsoft tools, including Microsoft 365, PowerPoint, Power BI, Microsoft Fabric, Word and Excel, in product development activities."),
                tr("Explorei o Minecraft Education como recurso de aprendizagem, colaboração e desenvolvimento de produtos.",
                   "I explored Minecraft Education as a resource for learning, collaboration and product development."),
                tr("Aprendi sobre metodologia ágil aplicada ao desenvolvimento de produtos, com foco em planejamento, colaboração e evolução das soluções.",
                   "I learned about agile methodology applied to product development, focusing on planning, collaboration and improving solutions."),
                tr("Explorei a aplicação da IA em soluções tecnológicas, relacionando o aprendizado técnico à identificação de problemas e possibilidades de uso em produtos.",
                   "I explored AI applications in technology solutions, connecting technical learning to identifying problems and opportunities for product use."),
                tr("Essa experiência integra minha trajetória de estudos em IA generativa, hoje direcionada à integração de LLMs, RAG e agentes em aplicações de software.",
                   "This experience is part of my learning path in generative AI, now focused on integrating LLMs, RAG and agents into software applications."),
            ],
        },
        "skills": [
            ("python", tr("Python e ambiente", "Python & environment"), [
                ("python", "Python"), ("terminal", "pip"), ("code-xml", "VS Code"),
                ("terminal", "Conda"), ("layers", "Poetry"), ("folder-open", "pathlib"),
                ("terminal", "uv"), ("code-xml", "Live Share"),
                ("layers", "python-dotenv"), ("terminal", "venv"),
            ]),
            ("server", tr("Engenharia de software", "Software engineering"), [
                ("fastapi", "FastAPI"), ("django", "Django"), ("plug", tr("APIs REST", "REST APIs")),
                ("git", "Git"), ("github", "GitHub"), ("list-checks", "pytest"),
                ("list-checks", "Ruff"), ("code-xml", "Pydantic"), ("server", "Uvicorn"),
                ("plug", "OpenAPI"), ("plug", "Swagger"), ("plug", "OAuth"),
                ("code-xml", "JSON"), ("code-xml", "Markdown"), ("globe", "HTTP / HTTPS"),
                ("database", "SQLAlchemy"), ("plug", "JWT"), ("plug", "HTTPX"),
                ("database", "Alembic"), ("nodedotjs", "Node.js"), ("java", "Java"),
                ("springboot", "Spring Boot"),
            ]),
            ("database", tr("Bancos de dados e engenharia de dados", "Databases & data engineering"), [
                ("table-2", "SQL"), ("database", "SQLite"), ("postgresql", "PostgreSQL"),
                ("sqlserver", "SQL Server"), ("database", "MongoDB"), ("database", "DuckDB"),
                ("sparkles", "Apache Spark"), ("sparkles", "PySpark"),
                ("workflow", "Apache Airflow"), ("workflow", "Apache Kafka"),
                ("workflow", "dbt"), ("layers", "Apache Parquet"), ("layers", "PyArrow"),
                ("workflow", tr("Modelagem de dados", "Data modeling")),
            ]),
            ("table-2", tr("Análise e visualização de dados", "Data analysis & visualization"), [
                ("code-xml", "Jupyter"), ("code-xml", "JupyterLab"), ("code-xml", "ipykernel"),
                ("table-2", "NumPy"), ("table-2", "pandas"), ("table-2", "Polars"),
                ("table-2", "SciPy"), ("table-2", "statsmodels"), ("table-2", "Matplotlib"),
                ("table-2", "Seaborn"), ("table-2", "Plotly"), ("table-2", "Power BI"),
            ]),
            ("brain-circuit", tr("Machine learning e engenharia de IA", "Machine learning & AI engineering"), [
                ("sparkles", tr("IA generativa", "Generative AI")), ("messages-square", "LLMs"),
                ("scan-search", "RAG"), ("bot", tr("Agentes de IA", "AI agents")),
                ("brain-circuit", "Scikit-learn"), ("brain-circuit", "PyTorch"),
                ("sparkles", "Hugging Face"), ("brain-circuit", "Transformers"),
                ("code-xml", "SentencePiece"), ("bot", "Ollama"),
                ("python", tr("Cliente Python do Ollama", "Ollama Python client")),
                ("panels-top-left", "Streamlit"), ("workflow", "LangChain"),
                ("workflow", "LangGraph"), ("plug", "Model Context Protocol (MCP)"),
            ]),
            ("globe", tr("Infraestrutura e nuvem", "Infrastructure & cloud"), [
                ("terminal", "Linux"), ("terminal", "Bash"), ("terminal", "PowerShell"),
                ("layers", "Terraform"), ("globe", "Amazon Web Services (AWS)"),
                ("terminal", "AWS SAM CLI"), ("database", "DynamoDB Local"),
                ("list-checks", "Moto"), ("database", "SeaweedFS"), ("layers", "LocalStack"),
                ("googlecloud", "Google Cloud"),
            ]),
            ("panels-top-left", "Front-end", [
                ("html5", "HTML5"), ("css3", "CSS3"), ("tailwindcss", "Tailwind CSS"),
            ]),
            ("terminal", tr("DevOps e MLOps", "DevOps & MLOps"), [
                ("github", "GitHub Actions"), ("docker", "Docker"), ("docker", "Docker Compose"),
                ("layers", "Kubernetes"), ("scan-search", "Prometheus"), ("table-2", "Grafana"),
                ("workflow", "MLflow"), ("git", "DVC"), ("code-xml", "YAML"),
                ("list-checks", tr("Testes automatizados", "Automated testing")),
            ]),
        ],
        "projects": [
            {
                "name": "Basketball Practice", "site": "https://basketballpractice.com.br/",
                "instagram": "https://www.instagram.com/thebasketballpractice/",
                "summary": tr("Plataforma por assinatura para jogadores de basquete planejarem, executarem e registrarem seus treinos individuais.",
                              "A subscription platform for basketball players to plan, follow and log individual workouts."),
                "features": [
                    tr("Catálogo de exercícios e planejamento de rotinas.", "Exercise catalog and workout planning."),
                    tr("Sessões guiadas e acompanhamento de desempenho.", "Guided sessions and performance tracking."),
                    tr("Histórico de treinos e evolução ao longo do tempo.", "Workout history and progress over time."),
                    tr("Autenticação de usuários, assinaturas e pagamentos com Mercado Pago.", "User authentication, subscriptions and payments through Mercado Pago."),
                ],
                "stack": ["React", "TypeScript", "Node.js", "Express", "PostgreSQL", "Mercado Pago"],
                "images": [
                    ("basketball", tr("Início do Basketball Practice", "Basketball Practice homepage")),
                    ("treinos", tr("Sessão guiada de arremessos com cronômetro", "Guided shooting session with timer")),
                    ("rotina", tr("Planejamento da rotina semanal", "Weekly training schedule")),
                ],
            },
        ],
        "education": {
            "school": "Universidade Paulista — UNIP",
            "course": tr("Análise e Desenvolvimento de Sistemas", "Systems Analysis and Development"),
            "level": tr("Graduação tecnológica", "Technology degree"),
        },
        "credentials": [
            {
                "title": "Claude Academy: Claude 101",
                "issuer": "Anthropic",
                "logo": "anthropic",
                "issued": "2026-12",
                "date": tr("dezembro de 2026", "December 2026"),
                "skills": [tr("Claude da Anthropic", "Anthropic Claude")],
                "url": "https://academy.claude.com/verify/f0780a1e4da2fa26d7556314e2b31c8f",
            },
            {
                "title": tr("Formação Backend Java", "Java Back-end Training"),
                "issuer": "Alura",
                "logo": "alura",
                "issued": "2026-01",
                "date": tr("janeiro de 2026", "January 2026"),
                "skills": ["Java", "Spring Framework"],
            },
        ],
        "contact": tr("Estou aberto a novos desafios, oportunidades e conexões nas áreas de engenharia de software, desenvolvimento back-end e inteligência artificial.",
                      "I’m open to new challenges, opportunities and connections in software engineering, back-end development and artificial intelligence."),
    }
    # A faixa acompanha as habilidades e as ferramentas dos projetos.
    technologies = {name: icon for _, _, items in portfolio["skills"] for icon, name in items}
    project_icons = {"React": "code-xml", "TypeScript": "code-xml", "Express": "server",
                     "Mercado Pago": "plug", "Spring Framework": "springboot"}
    for item in portfolio["projects"] + portfolio["credentials"]:
        for name in item.get("stack", item.get("skills", [])):
            technologies.setdefault(name, project_icons.get(name, "sparkles"))
    portfolio["tech"] = [(icon, name) for name, icon in technologies.items()]
    return portfolio
