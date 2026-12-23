"""Conteúdo do portfólio. Os pares de texto seguem a ordem PT, EN."""

NAME = "Eduardo Lopes"
EMAIL = "deveducontato@gmail.com"
GITHUB = "https://github.com/EduardoLafaiety"
LINKEDIN = "https://www.linkedin.com/in/eduardolafaietylopes/"
ACCENT = "#ff762c"
TECH = [
    ("python", "Python"), ("fastapi", "FastAPI"), ("django", "Django"),
    ("postgresql", "PostgreSQL"), ("docker", "Docker"), ("git", "Git"),
    ("googlecloud", "Google Cloud"), ("nodedotjs", "Node.js"),
]


def content(lang: str) -> dict:
    def tr(pt, en):
        return pt if lang == "pt" else en

    return {
        "lang": lang,
        "name": NAME,
        "email": EMAIL,
        "github": GITHUB,
        "linkedin": LINKEDIN,
        "socials": [("github", "GitHub", GITHUB), ("linkedin", "LinkedIn", LINKEDIN)],
        "tech": TECH,
        "nav": {
            "inicio": tr("Início", "Home"), "sobre": tr("Sobre", "About"),
            "experiencia": tr("Experiência", "Experience"),
            "habilidades": tr("Habilidades", "Skills"), "projetos": tr("Projetos", "Projects"),
            "formacao": tr("Formação", "Education"), "contato": tr("Contato", "Contact"),
        },
        "role": tr("Engenheiro de Software & Inteligência Artificial",
                   "Software & Artificial Intelligence Engineer"),
        "intro": tr("Desenvolvo APIs, sistemas back-end e soluções de inteligência artificial, conectando engenharia de software, dados e tecnologia.",
                    "I build APIs, back-end systems and AI solutions that bring together software engineering, data and technology."),
        "open": tr("Aberto a novos desafios", "Open to new challenges"),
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
                tr("Fiz parte da primeira equipe de desenvolvimento da plataforma de mentoria e colaborei na evolução do produto.",
                   "I was part of the mentoring platform’s first development team and helped shape the product."),
                tr("Desenvolvi funcionalidades com Python e Django e criei interfaces com HTML, CSS e Tailwind CSS.",
                   "I built features with Python and Django and created interfaces with HTML, CSS and Tailwind CSS."),
                tr("Trabalhei com serviços do Google Cloud e usei Git e GitHub para versionar o código.",
                   "I worked with Google Cloud services and used Git and GitHub for version control."),
            ],
            "stack": ["Python", "Django", "Google Cloud"],
        },
        "initiative": {
            "title": "ColAI", "partners": "Gerando Falcões & Microsoft",
            "text": tr("Participei do ColAI para aprender a aplicar inteligência artificial no desenvolvimento de produtos tecnológicos.",
                       "I joined ColAI to learn how to apply artificial intelligence to the development of technology products."),
        },
        "skills": [
            ("server", "Back-end", ["Python", "FastAPI", "Django", "Node.js", "Java", "Spring Boot", "APIs REST" if lang == "pt" else "REST APIs"]),
            ("database", tr("Banco de dados", "Databases"), ["PostgreSQL", "SQL Server", "SQL", tr("Modelagem de dados", "Data modeling")]),
            ("brain-circuit", tr("Inteligência Artificial", "Artificial Intelligence"),
             [tr("IA generativa", "Generative AI"), "LLMs", "RAG", tr("Agentes de IA", "AI agents")]),
            ("panels-top-left", "Front-end", ["HTML5", "CSS3", "Tailwind CSS"]),
            ("terminal", tr("DevOps e ferramentas", "DevOps & tools"),
             ["Docker", "Git", "GitHub", "Google Cloud", tr("Testes automatizados", "Automated testing")]),
        ],
        "projects": [
            {
                "name": "Basketball Practice", "site": "https://basketballpractice.com.br/",
                "status": tr("Em produção", "In production"),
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
            {
                "name": "FinTrack", "site": "https://eduardolafaiety.github.io/FinTrack/",
                "repo": GITHUB + "/FinTrack", "status": tr("Código público", "Public repository"),
                "summary": tr("Aplicação de gestão financeira pessoal para registrar receitas, despesas e transferências e acompanhar o saldo do mês.",
                              "A personal finance app for recording income, expenses and transfers and tracking the monthly balance."),
                "features": [
                    tr("Painel com saldo diário e extrato filtrado por data.", "Daily balance chart and date-filtered transactions."),
                    tr("Controle de orçamentos e lançamentos recorrentes.", "Budgets and recurring transactions."),
                    tr("Demonstração interativa sem conexão bancária.", "Interactive demo with no bank connection."),
                ],
                "stack": ["Python", "FastAPI", "PostgreSQL", "React", "TypeScript", "Three.js"],
                "images": [
                    ("painel", tr("Painel da demonstração do FinTrack", "FinTrack demo dashboard")),
                    ("relatorios", tr("Relatórios de saldo, receitas e despesas", "Balance, income and expense reports")),
                    ("apresentacao", tr("Apresentação do FinTrack", "FinTrack landing page")),
                ],
            },
        ],
        "education": {
            "school": "Universidade Paulista — UNIP",
            "course": tr("Análise e Desenvolvimento de Sistemas", "Systems Analysis and Development"),
            "level": tr("Graduação tecnológica", "Technology degree"),
        },
        "contact": tr("Estou aberto a novos desafios, oportunidades e conexões nas áreas de engenharia de software, desenvolvimento back-end e inteligência artificial.",
                      "I’m open to new challenges, opportunities and connections in software engineering, back-end development and artificial intelligence."),
    }
