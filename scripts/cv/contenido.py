"""Textos del CV, en español y en inglés. Para cambiar el CV se cambia aquí.

Las cifras tienen que coincidir con las de la web (src/content) y con el
registro de resultados del repo de atril.
"""

WEB = "https://victorprim.com"
CASO = f"{WEB}/proyectos/chatbot-rag"
GITHUB = "https://github.com/PRIMCODIN"
LINKEDIN = "https://www.linkedin.com/in/victor-prim-romero"
CORREO = "vprimromero@gmail.com"


def a(url: str, texto: str) -> str:
    return f'<a href="{url}" color="#1d4ed8">{texto}</a>'


CONTACTO = " · ".join(
    [
        a(WEB, "victorprim.com"),
        a(GITHUB, "github.com/PRIMCODIN"),
        a(LINKEDIN, "linkedin.com/in/victor-prim-romero"),
        a(f"mailto:{CORREO}", CORREO),
    ]
)

ES = {
    "archivo": "cv-victor-prim-romero.pdf",
    "lang": "es",
    "titulo": "CV · Víctor Prim Romero",
    "titular": "Desarrollador backend · IA aplicada",
    "contacto": CONTACTO,
    "lugar": "Barcelona (presencial o híbrido) o remoto",
    "resumen": (
        "Desarrollador backend con foco en IA aplicada. Construyo y opero sistemas en producción de "
        "principio a fin: API en Python, automatización con aprobación humana, RAG con evaluación y "
        "despliegue en Linux con Docker."
    ),
    "secciones": [
        (
            "Experiencia",
            [
                {
                    "titulo": "Desarrollador de aplicaciones, automatización e IA",
                    "donde": "Grupo inmobiliario, Barcelona",
                    "fechas": "oct. 2026 – actualidad",
                    "puntos": [
                        "Único desarrollador del área digital: diseño, construyo y opero los sistemas internos.",
                        "API REST de entrada de contactos (PHP): autenticación por clave compartida, filtros "
                        "contra bots, límite por IP y guardado antes del envío para no perder ningún contacto.",
                        "Publicación con aprobación humana (Python, n8n, Docker): microservicio en un contenedor "
                        "endurecido y flujo de 40 nodos con validación, visto bueno, copia de la versión "
                        "anterior y comprobación posterior.",
                        "Extracción de facturas con un LLM: salida con esquema JSON y validación determinista. "
                        "En piloto, con datos de prueba.",
                        "Servidor propio con Docker Compose, PostgreSQL y n8n: un usuario de base de datos por "
                        "servicio, sin puertos expuestos y copia diaria con restauración probada.",
                    ],
                },
                {
                    "titulo": "Desarrollador backend e integración de IA (prácticas)",
                    "donde": "YMRO Technologies, Barcelona",
                    "fechas": "mar. – sept. 2026",
                    "puntos": [
                        "Flujos en n8n y Dify entre una app Flutter y los servicios de IA, con el contrato de "
                        "datos y el manejo de errores. Equipo de seis personas.",
                        "Agente acotado con RAG e integración de Google Calendar por OAuth.",
                    ],
                },
            ],
        ),
        (
            "Proyecto principal",
            [
                {
                    "titulo": "Atril, chatbot RAG multi-tenant en producción",
                    "donde": a(WEB, "demo") + " · " + a(CASO, "caso de estudio"),
                    "fechas": "ago. 2026 – actualidad",
                    "puntos": [
                        "FastAPI con streaming SSE, PostgreSQL con pgvector y embeddings bge-m3 en servidor "
                        "propio. Agente con herramientas y aislamiento entre tenants verificado con tests.",
                        "Evaluación por tenant: cambiar el modelo de embeddings subió el eval del tenant de "
                        "prueba de 11/20 a 17/20. El eval de mi perfil está en 20/21.",
                        "Eval conversacional con regresiones sacadas de fallos reales y 384 tests con pytest.",
                        "Control de costes: presupuesto diario de tokens, tope por IP y límite de peticiones. "
                        "Latencia medida por etapa.",
                    ],
                },
            ],
        ),
        (
            "Otros proyectos",
            [
                {
                    "linea": "<b>Sistema bancario</b>: dos apps Android sobre Supabase con seguridad a nivel de "
                    "fila y chatbot en n8n. Kotlin. " + a(f"{GITHUB}/appBancaria", "Código")
                },
                {
                    "linea": "<b>Flag Challenge</b>: juego web con clasificación en tiempo real. React y Supabase. "
                    + a(f"{GITHUB}/flagQuiz", "Código")
                },
            ],
        ),
        (
            "Formación e idiomas",
            [
                {
                    "linea": "<b>CFGS Desarrollo de Aplicaciones Multiplataforma (DAM)</b>, Davante MEDAC · "
                    "2.º curso, desde sept. 2025"
                },
                {"linea": "Castellano y catalán nativos · Inglés C1"},
            ],
        ),
        (
            "Habilidades",
            [
                {
                    "linea": "<b>Backend:</b> Python, FastAPI, Pydantic, SQL, PostgreSQL, pgvector, Supabase, pytest"
                },
                {
                    "linea": "<b>IA aplicada:</b> RAG, embeddings, evaluación de LLM, agentes con herramientas, "
                    "salida estructurada, API de Anthropic, Ollama"
                },
                {
                    "linea": "<b>Infraestructura y automatización:</b> Linux, Docker, Caddy, Cloudflare Workers, "
                    "Git, n8n, webhooks, OAuth"
                },
                {"linea": "<b>También:</b> TypeScript, React, Kotlin, Flutter, PHP, Claude Code"},
            ],
        ),
        (
            "Antes del software",
            [
                {
                    "linea": "Soporte técnico telefónico en Securitas Direct (2024 – 2025), crupier en el Casino de "
                    "Barcelona (2022 – 2023) y tienda en Lindt (2019 – 2020): trato con clientes bajo presión."
                },
            ],
        ),
    ],
}

EN = {
    "archivo": "cv-victor-prim-romero-en.pdf",
    "lang": "en",
    "titulo": "Resume · Víctor Prim Romero",
    "titular": "Backend Developer · Applied AI",
    "contacto": CONTACTO,
    "lugar": "Barcelona, Spain (on-site or hybrid) or remote",
    "resumen": (
        "Backend developer focused on applied AI. I build and run production systems end to end: Python APIs, "
        "automation with human approval, RAG with evaluation, and Linux deployment with Docker."
    ),
    "secciones": [
        (
            "Experience",
            [
                {
                    "titulo": "Applications Developer, Automation & AI",
                    "donde": "Real-estate group, Barcelona",
                    "fechas": "Oct 2026 – present",
                    "puntos": [
                        "Sole developer of the digital area: I design, build and operate the internal systems.",
                        "Lead-intake REST API (PHP): shared-secret authentication, anti-bot checks, per-IP rate "
                        "limiting and store-before-send so no lead is lost.",
                        "Publishing with human approval (Python, n8n, Docker): a microservice in a hardened "
                        "container and a 40-node workflow with validation, sign-off, rollback copy and "
                        "post-publish checks.",
                        "Invoice extraction with an LLM: JSON-schema output and deterministic validation. In "
                        "pilot, on test data.",
                        "Self-hosted server with Docker Compose, PostgreSQL and n8n: one database user per "
                        "service, no exposed ports and daily backups with a tested restore.",
                    ],
                },
                {
                    "titulo": "Backend and AI Integration Developer (internship)",
                    "donde": "YMRO Technologies, Barcelona",
                    "fechas": "Mar – Sep 2026",
                    "puntos": [
                        "n8n and Dify workflows between a Flutter app and the AI services, including the data "
                        "contract and error handling. Team of six.",
                        "Scoped agent with RAG and Google Calendar integration via OAuth.",
                    ],
                },
            ],
        ),
        (
            "Main project",
            [
                {
                    "titulo": "Atril, multi-tenant RAG chatbot in production",
                    "donde": a(WEB, "live demo") + " · " + a(CASO, "case study"),
                    "fechas": "Aug 2026 – present",
                    "puntos": [
                        "FastAPI with SSE streaming, PostgreSQL with pgvector and self-hosted bge-m3 embeddings. "
                        "Tool-using agent, with tenant isolation verified by tests.",
                        "Per-tenant evaluation: switching the embedding model raised the test tenant's eval "
                        "from 11/20 to 17/20. The eval on my own profile stands at 20/21.",
                        "Conversational eval with regression cases from real failures, and 384 pytest tests.",
                        "Cost controls: daily token budget, per-IP cap and rate limiting. Per-stage latency "
                        "tracking.",
                    ],
                },
            ],
        ),
        (
            "Other projects",
            [
                {
                    "linea": "<b>Banking system</b>: two Android apps on Supabase with Row Level Security and an "
                    "n8n chatbot. Kotlin. " + a(f"{GITHUB}/appBancaria", "Code")
                },
                {
                    "linea": "<b>Flag Challenge</b>: web game with a real-time leaderboard. React and Supabase. "
                    + a(f"{GITHUB}/flagQuiz", "Code")
                },
            ],
        ),
        (
            "Education and languages",
            [
                {
                    "linea": "<b>Higher Vocational Diploma in Multiplatform Application Development (CFGS DAM)</b>, "
                    "Davante MEDAC · 2nd year, since Sep 2025"
                },
                {"linea": "Native Spanish and Catalan · English C1"},
            ],
        ),
        (
            "Skills",
            [
                {
                    "linea": "<b>Backend:</b> Python, FastAPI, Pydantic, SQL, PostgreSQL, pgvector, Supabase, pytest"
                },
                {
                    "linea": "<b>Applied AI:</b> RAG, embeddings, LLM evaluation, tool-using agents, structured "
                    "output, Anthropic API, Ollama"
                },
                {
                    "linea": "<b>Infrastructure and automation:</b> Linux, Docker, Caddy, Cloudflare Workers, Git, "
                    "n8n, webhooks, OAuth"
                },
                {"linea": "<b>Also:</b> TypeScript, React, Kotlin, Flutter, PHP, Claude Code"},
            ],
        ),
        (
            "Before software",
            [
                {
                    "linea": "Phone technical support at Securitas Direct (2024 – 2025), croupier at Casino de "
                    "Barcelona (2022 – 2023) and retail at Lindt (2019 – 2020): dealing with customers under "
                    "pressure."
                },
            ],
        ),
    ],
}
