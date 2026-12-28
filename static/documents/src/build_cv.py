#!/usr/bin/env python3
"""Builds both résumé PDFs. Edit the content below, then run: python3 build_cv.py"""
import pathlib
import subprocess

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent

ICONS = {
    "link": '<path d="M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1"/>',
    "case": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V4h8v3M3 12h18"/>',
    "send": '<path d="M3 4l18 3-8 14-2-8z M11 13l10-6"/>',
    "phone": '<circle cx="12" cy="12" r="10"/><path d="M8 8c0 5 3 8 8 8l1-2-3-1-1 1c-2-1-3-2-3-3l1-1-1-3z"/>',
    "mail": '<rect x="2" y="5" width="20" height="14" rx="1"/><path d="M2 6l10 7 10-7"/>',
}

CSS = """
@page { size: Letter; margin: 14mm 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font: 9pt/1.55 Lato, sans-serif; color: #555; padding: 0 17mm; -webkit-print-color-adjust: exact; }
h1, h2, h3, .role { font-family: Montserrat, sans-serif; color: #2b2b2b; }
header { display: grid; grid-template-columns: 1fr auto; gap: 8mm; border-bottom: 1px solid #333; padding-bottom: 4mm; }
h1 { font-size: 27pt; line-height: 1.15; text-transform: uppercase; }
.role { font-size: 15pt; font-weight: 400; letter-spacing: .14em; text-transform: uppercase; color: #555; margin: 2mm 0 4mm; }
.row { display: flex; gap: 6mm; font-size: 8.5pt; }
.row span, .links a { display: flex; align-items: center; gap: 2.5mm; }
.links { display: flex; flex-direction: column; justify-content: center; gap: 4mm; font-size: 8.5pt; }
.links a, a { color: inherit; text-decoration: none; }
svg { width: 4.6mm; height: 4.6mm; fill: none; stroke: #222; stroke-width: 1.5; flex: none; }
h2 { font-size: 11pt; text-transform: uppercase; margin: 5mm 0 3mm; break-after: avoid; }
.about { border-bottom: 1px solid #333; padding-bottom: 4mm; }
.job { margin-bottom: 5mm; }
.job header { display: block; border: 0; padding: 0; break-inside: avoid; break-after: avoid; }
h3 { font-size: 10.5pt; }
.date { font-size: 9.5pt; margin: 1mm 0 2mm; }
ul { padding-left: 5mm; margin-top: 2mm; }
li { break-inside: avoid; margin-bottom: .6mm; }
.block { border-top: 1px solid #333; margin-top: 3mm; break-inside: avoid; }
.cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7mm; }
.cols ul { margin: 0; padding-left: 4mm; }
.cols h2 { margin-top: 3mm; }
.edu strong { display: block; color: #333; }
"""

COMMON_SKILLS_STACK = "Node.js, Express, MySQL, Next.js, React, TypeScript, Tailwind, Flutter"

CONTENT = {
    "Es": {
        "lang": "es",
        "about_h": "Acerca de mí",
        "about": "Desarrollador Full Stack con experiencia profesional desde 2023. Desarrollo, administro y mantengo proyectos para negocios: aplicaciones web y móviles, APIs, bases de datos, infraestructura y resolución de errores en producción. Trabajo en remoto.",
        "exp_h": "Experiencia profesional",
        "jobs": [
            ("Fullstack Developer", "RAG - 11/2024-ACT",
             "Único desarrollador de la plataforma, a cargo de cinco proyectos: la API central, el panel de administración, la web de vendedores, la aplicación móvil y un marketplace en desarrollo.",
             [("Stack utilizado", COMMON_SKILLS_STACK + "."),
              ("Arquitectura", "Migración de monolitos a una API de servicios consumida por los front-ends, aplicando Clean Architecture, con una mejora notable en los tiempos de carga."),
              ("Herramientas internas", "Automatización de tareas manuales del equipo, como cambios de estado que antes se hacían directamente en otra base de datos."),
              ("UX/UI", "Trabajo conjunto con diseño para mejorar las pantallas que usan los colaboradores."),
              ("Infraestructura y despliegue", "Administración de VPS en Hostinger con despliegue continuo desde Git."),
              ("Producción", "Diagnóstico y solución de errores reportados por clientes y equipo interno."),
              ("Liderazgo técnico", "Desarrollador junior a cargo durante 6 meses y participación en entrevistas técnicas.")]),
            ("Desarrollo Web", "Jasoeh - 11/2026-12/2026",
             "Sitio web para un negocio de jardinería y poda de árboles en Guadalajara, construido con Astro.", []),
            ("Full Stack Developer", "Vitalist - 01/2026-ACT",
             "Aplicación de auto-seguimiento de métricas personales, en evolución con actualizaciones frecuentes. Stack: Next.js, React, TypeScript, Express y MySQL.", []),
            ("Desarrollo Web", "Cliente independiente - 05/2025",
             "Contribuí al diseño, desarrollo y despliegue de un sitio web para un profesional con discapacidad visual. El proyecto requirió empatía, escucha activa y adaptabilidad para traducir su visión en una solución accesible, funcional y atractiva.",
             [("Diseño UX/UI accesible", "Selección de plantilla y estructura visual considerando la accesibilidad y usabilidad para personas con discapacidad visual."),
              ("Gestión de requerimientos", "Entrevistas y sesiones de validación para asegurar que cada funcionalidad respondiera a sus necesidades.")]),
            ("Desarrollador Web", "Epack envíos 04/2024 - 08/2024",
             "Contribuí a un equipo de desarrolladores en el mantenimiento y actualización de un sitio web, mejorando la escalabilidad y el rendimiento del sistema.",
             [("Optimización de aplicaciones web", "Mejoré la visualización y funcionalidad de las aplicaciones."),
              ("Desarrollo ágil", "Implementé nuevas características en plazos reducidos."),
              ("Desarrollo de blog dinámico", "Blog alimentado por una base de datos, con publicaciones en tarjetas interactivas."),
              ("Debugging y mantenimiento", "Depuración de errores y mantenimiento para asegurar estabilidad y rendimiento.")]),
            ("Freelance Developer", "Freelance 01/2023 - 04/2024",
             "Participé en el desarrollo de componentes front-end y back-end en varios proyectos.",
             [("Sistema de gestión de usuarios", "Sistema CRUD en PHP y MySQL."),
              ("TextDetector", "Análisis de emociones en texto en tiempo real con Python y Flask."),
              ("FaceCrop", "Aplicación para recortar fotos mediante detección de rostros y emparejamiento con base de datos.")]),
        ],
        "hard_h": "Hard skills",
        "hard": [("Lenguajes", "JavaScript, TypeScript, PHP, Python, Dart, HTML/CSS"),
                 ("Frameworks", "React, Next.js, Express, Flutter, Astro, Tailwind, Laravel, Flask, Django"),
                 ("Bases de datos", "MySQL, MongoDB"),
                 ("Cloud", "VPS, Hostinger, Cloudflare R2, Firebase, IBM"),
                 ("Orquestadores", "Docker, Kubernetes")],
        "more": [("Arquitectura", "Clean Architecture, APIs REST, MVC"),
                 ("Testing", "Jest, Vitest, debugging en producción"),
                 ("Despliegue", "Continuo desde Git, Plesk"),
                 ("Diseño web", "Responsive, accesibilidad, UX/UI")],
        "soft_h": "Soft skills",
        "soft": ["Liderazgo técnico y colaboración", "Comunicación con perfiles no técnicos",
                 "Autonomía y responsabilidad", "Aprendizaje rápido y adaptabilidad"],
        "idiom_h": "Idiomas",
        "idioms": ["Inglés (B1)", "Español (nativo)"],
        "edu_h": "Educación",
        "psych": "Licenciatura en Psicología",
    },
    "En": {
        "lang": "en",
        "about_h": "About me",
        "about": "Full Stack Developer with professional experience since 2023. I build, manage and maintain projects for businesses: web and mobile applications, APIs, databases, infrastructure and production troubleshooting. I work remotely.",
        "exp_h": "Professional experience",
        "jobs": [
            ("Fullstack Developer", "RAG - 11/2024-Present",
             "Sole developer of the platform, in charge of five projects: the central API, the admin panel, the seller website, the mobile app and a marketplace in development.",
             [("Stack", COMMON_SKILLS_STACK + "."),
              ("Architecture", "Migrated monoliths to a service API consumed by the front-ends, applying Clean Architecture, noticeably improving load times."),
              ("Internal tools", "Automated manual team tasks, such as status changes previously made directly in a separate database."),
              ("UX/UI", "Worked alongside design to improve the screens used by staff."),
              ("Infrastructure and deployment", "Manage a Hostinger VPS with continuous deployment from Git."),
              ("Production", "Diagnose and fix issues reported by customers and the internal team."),
              ("Technical leadership", "Led a junior developer for 6 months and take part in technical interviews.")]),
            ("Web Development", "Jasoeh - 11/2026-12/2026",
             "Website for a gardening and tree pruning business in Guadalajara, built with Astro.", []),
            ("Full Stack Developer", "Vitalist - 01/2026-Present",
             "Personal self-tracking metrics application, evolving with frequent updates. Stack: Next.js, React, TypeScript, Express and MySQL.", []),
            ("Web Development", "Independent client - 05/2025",
             "Contributed to the design, development and deployment of a website for a visually impaired professional. The project required empathy, active listening and adaptability to turn their vision into an accessible, functional and attractive solution.",
             [("Accessible UX/UI design", "Chose the template and visual structure with accessibility and usability for visually impaired people in mind."),
              ("Requirements management", "Interviews and validation sessions to make sure every feature met their needs.")]),
            ("Web Developer", "Epack envíos 04/2024 - 08/2024",
             "Contributed to a development team maintaining and updating a website, improving the scalability and performance of the system.",
             [("Web application optimization", "Improved the display and functionality of the applications."),
              ("Agile development", "Delivered new features in short timeframes."),
              ("Dynamic blog development", "Database-driven blog showing posts as interactive cards."),
              ("Debugging and maintenance", "Fixed bugs and maintained the application to keep it stable and fast.")]),
            ("Freelance Developer", "Freelance 01/2023 - 04/2024",
             "Helped develop front-end and back-end components across several projects.",
             [("User management system", "CRUD system in PHP and MySQL."),
              ("TextDetector", "Real-time emotion analysis of text with Python and Flask."),
              ("FaceCrop", "Application that crops photos using face detection and matches them against a database.")]),
        ],
        "hard_h": "Hard skills",
        "hard": [("Languages", "JavaScript, TypeScript, PHP, Python, Dart, HTML/CSS"),
                 ("Frameworks", "React, Next.js, Express, Flutter, Astro, Tailwind, Laravel, Flask, Django"),
                 ("Databases", "MySQL, MongoDB"),
                 ("Cloud", "VPS, Hostinger, Cloudflare R2, Firebase, IBM"),
                 ("Orchestration", "Docker, Kubernetes")],
        "more": [("Architecture", "Clean Architecture, REST APIs, MVC"),
                 ("Testing", "Jest, Vitest, production debugging"),
                 ("Deployment", "Continuous from Git, Plesk"),
                 ("Web design", "Responsive, accessibility, UX/UI")],
        "soft_h": "Soft skills",
        "soft": ["Technical leadership and teamwork", "Communication with non-technical people",
                 "Autonomy and ownership", "Fast learning and adaptability"],
        "idiom_h": "Languages",
        "idioms": ["English (B1)", "Spanish (native)"],
        "edu_h": "Education",
        "psych": "Psychology (undergraduate studies)",
    },
}


def icon(name):
    return f'<svg viewBox="0 0 24 24">{ICONS[name]}</svg>'


def bullets(pairs):
    if not pairs:
        return ""
    return "<ul>" + "".join(f"<li><strong>{a}:</strong> {b}</li>" for a, b in pairs) + "</ul>"


def items(values):
    return "<ul>" + "".join(f"<li>{v}</li>" for v in values) + "</ul>"


def render(c):
    jobs = "".join(
        f'<div class="job"><header><h3>{role}</h3><p class="date">{date}</p><p>{text}</p></header>{bullets(b)}</div>'
        for role, date, text, b in c["jobs"]
    )
    links = [("link", "https://github.com/CarlosMorales34"),
             ("case", "https://carlos.devlyfesoft.com"),
             ("send", "https://www.linkedin.com/in/carlos-morales1134/")]
    links_html = "".join(f'<a href="{u}">{icon(i)}{u}</a>' for i, u in links)
    return f"""<!doctype html><html lang="{c['lang']}"><head><meta charset="utf-8">
<title>CV Carlos Morales</title>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Montserrat:wght@400;700&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div><h1>Carlos Morales</h1><p class="role">Full Stack Developer</p>
<div class="row"><span>{icon('phone')}(+52) 33337-20692</span><span>{icon('mail')}devforimpr26sam@gmail.com</span></div></div>
<div class="links">{links_html}</div></header>
<section class="about"><h2>{c['about_h']}</h2><p>{c['about']}</p></section>
<h2>{c['exp_h']}</h2>{jobs}
<section class="block"><div class="cols">
<div><h2>{c['hard_h']}</h2>{bullets(c['hard'])}</div>
<div><h2>&nbsp;</h2>{bullets(c['more'])}</div>
<div><h2>{c['soft_h']}</h2>{items(c['soft'])}<h2>{c['idiom_h']}</h2>{items(c['idioms'])}</div>
</div></section>
<section class="block"><h2>{c['edu_h']}</h2><div class="cols edu">
<p><strong>{c['psych']}</strong>UdG (2020-2021)</p>
<p><strong>Full Stack Development</strong>Coursera IBM (2024-act)</p>
<p><strong>Front End Development</strong>Coursera IBM (2023)</p>
</div></section>
</body></html>"""


for code, content in CONTENT.items():
    source = HERE / f"cv-{code.lower()}.html"
    source.write_text(render(content), encoding="utf-8")
    target = OUT / f"CarlosMoralesCV{code}.pdf"
    subprocess.run(
        [CHROME, "--headless=new", "--no-pdf-header-footer", "--virtual-time-budget=10000",
         f"--print-to-pdf={target}", source.as_uri()],
        check=True, capture_output=True,
    )
    source.unlink()
    print("built", target.name)
