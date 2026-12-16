"""Gera as páginas do portfólio (dez. 2026): início, sobre, projetos, diário e contato.

Todas usam o mesmo cabeçalho e rodapé. O diário vem de conteudo/diario.json:
para publicar uma atualização, acrescente um item no topo desse arquivo e rode
`python3 tools/paginas.py` na raiz do repositório.
"""
import html
import json
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST = ROOT / "src" / "dist"
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
EMAIL = "lucasouza1975@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/lucas-souza-09401a301/"
GITHUB = "https://github.com/lucasouzadev"

NAV = [("sobre", "sobre/"), ("projetos", "projetos/"), ("diário", "diario/"), ("contato", "contato/")]

ICONS = {
    "github": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.8c-2.8.6-3.4-1.2-3.4-1.2-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.4 1.1 2.9.8.1-.6.4-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .6 1.4.2 2.4.1 2.7.7.7 1 1.6 1 2.7 0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0 0 12 2Z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3V9.5Zm6.5 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4V9.5Z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M3.5 5.5h17v13h-17z"/><path fill="none" stroke="currentColor" stroke-width="2" d="m4 6 8 7 8-7"/></svg>',
}

GLOBE = '<svg class="language-icon" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg>'

PROJETOS = [
    {"nome": "Dialetto", "frase": "Versionamento de projetos musicais.", "img": "dialetto", "alt": "Página inicial do Dialetto em pontos azuis",
     "tags": ["React", "TypeScript", "Supabase", "Capacitor"], "href": "dialetto/", "externo": False},
    {"nome": "Monologue", "frase": "Diário local-first para iPhone.", "img": "monologue", "alt": "Arte do Monologue em pontos rosa",
     "tags": ["React Native", "TypeScript", "Swift", "SQLite"], "href": "monologue/", "externo": False},
    {"nome": "Cmovee", "frase": "Tarefas como missões num mapa.", "img": "cmovee", "alt": "Mapa do Cmovee em pontos vermelhos",
     "tags": ["Svelte", "TypeScript", "Three.js", "Capacitor"], "href": "https://cmovee.ponto.club", "externo": True},
    {"nome": "Sonata", "frase": "Um afinador que grava.", "img": "sonata", "alt": "Tela do Sonata em pontos azuis",
     "tags": ["Svelte", "TypeScript", "Capacitor", "Swift · Kotlin"], "href": "https://sonata.ponto.club", "externo": True},
    {"nome": "Octa", "frase": "Biblioteca de vídeos feita só de links.", "img": "octa", "alt": "Tela do Octa em pontos rosa",
     "tags": ["Svelte", "TypeScript", "PWA", "Go"], "href": "https://octa.ponto.club", "externo": True},
    {"nome": "Agent Kit", "frase": "Um processo verificável para agentes de código.", "img": "agent-kit", "alt": "Arte do Agent Kit em pontos vermelhos",
     "tags": ["Agent Skills", "Hooks", "GitHub Actions"], "href": "agent-kit/", "externo": False},
]

ESTUDOS = [
    ("../projetos/ebac-talks/index.html", "EBAC Talks", "Landing page com contagem regressiva", "HTML · JavaScript"),
    ("https://github.com/lucasouzadev/EBAC-Calculadora-de-medias", "Calculadora de médias", "Notas, média e aprovação", "JavaScript"),
    ("https://github.com/lucasouzadev/EBAC-Bank-System", "Bank System", "Depósitos numa conta bancária", "JavaScript"),
    ("https://github.com/lucasouzadev/Loja-Virtual", "Loja virtual", "Layout de loja, primeiro projeto", "HTML · CSS"),
    ("https://github.com/lucasouzadev/Ebac_Bs", "Página responsiva", "Layout que se adapta à tela", "Bootstrap"),
    ("https://github.com/lucasouzadev/projeto_sass_ebac", "Introdução ao SASS", "Estilos com variáveis e aninhamento", "SASS"),
    ("https://github.com/lucasouzadev/Cosmopolitano-", "Cosmopolitano", "Site institucional do curso", "HTML · CSS"),
]


def e(text):
    return html.escape(text, quote=True)


def slug(post):
    import unicodedata
    texto = unicodedata.normalize("NFKD", post["titulo"]).encode("ascii", "ignore").decode().lower()
    return post["data"] + "-" + "-".join("".join(c if c.isalnum() else " " for c in texto).split())


def data_curta(iso):
    d = date.fromisoformat(iso)
    return f"{d.day:02d}.{d.month:02d}.{d.year}"


def head(title, description, up, extra=""):
    importmap = f'<script type="importmap">{{"imports":{{"three":"{up}vendor/three/three.module.min.js","three/addons/":"{up}vendor/three/addons/"}}}}</script>\n'
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
{importmap}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#1d1c1a">
<title>{e(title)}</title>
<link rel="icon" href="{up}identity-mark.svg" type="image/svg+xml">
<link rel="preload" href="{up}fonts/inter-tight-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script src="{up}theme.js"></script>
<link rel="stylesheet" href="{up}ponto.css">
<script type="module" src="{up}i18n.js"></script>
<script type="module" src="{up}shell.js"></script>
{extra}</head>
"""


def header(up, current):
    current_attr = ' aria-current="page"'
    links = "".join(
        f'<a href="{up}{href}"{current_attr if label == current else ""}>{e(label)}</a>' for label, href in NAV
    )
    toggle = '<button class="theme-toggle" type="button" role="switch" aria-checked="true" aria-label="Tema escuro"><span></span></button>'
    # No celular o menu fica no hambúrguer, como na referência; no computador, no topo.
    return f"""<header class="top">
  <div class="top-left">
    <a class="brand" href="{up or './'}">lucas souza</a>
    {toggle}
  </div>
  <nav class="top-nav" aria-label="Principal">{links}</nav>
  <button class="menu-button" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu"><span></span><span></span><span></span></button>
</header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="menu-head">
    <a class="brand" href="{up or './'}">lucas souza</a>
    <button class="menu-close" type="button" aria-label="Fechar menu"><svg viewBox="0 0 48 24" width="48" height="24" aria-hidden="true"><path d="M2 3 46 21M2 21 46 3" fill="none" stroke="currentColor" stroke-width="2.4"/></svg></button>
  </div>
  <nav class="menu-nav" aria-label="Menu">{links}</nav>
  <div class="menu-foot">
    <div class="clocks"><span>minha hora <time class="clock-mine">--:--</time></span><span>sua hora <time class="clock-yours">--:--</time></span></div>
    <div class="menu-tools">{toggle}<div class="menu-language"></div></div>
  </div>
</div>
"""


def footer(up):
    social = (
        f'<a href="{GITHUB}" target="_blank" rel="noopener" aria-label="GitHub">{ICONS["github"]}</a>'
        f'<a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{ICONS["linkedin"]}</a>'
        f'<a href="mailto:{EMAIL}?subject=Vaga" aria-label="E-mail">{ICONS["mail"]}</a>'
    )
    return f"""<footer class="bottom">
  <p class="rights">todos os direitos reservados · ponto.club ©</p>
  <div class="bottom-right">
    <div class="clocks"><span>minha hora <time class="clock-mine">--:--</time></span><span>sua hora <time class="clock-yours">--:--</time></span></div>
    <nav class="social" aria-label="Redes">{social}</nav>
    <div class="language-picker" hidden>{GLOBE}<select id="portfolio-language" aria-label="Idioma"></select></div>
  </div>
</footer>
"""


def page(path, body_class, title, description, up, current, main, extra=""):
    out = head(title, description, up, extra) + f'<body class="{body_class}">\n' + header(up, current) + main + footer(up) + "</body>\n</html>\n"
    target = DIST / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(out)


def inicio(posts):
    main = """<main class="home-main">
  <h1 class="visually-hidden">Lucas Souza, dev júnior. Construo apps do começo ao fim, com foco em mobile.</h1>
  <div class="stage" id="chain-stage">
    <p class="chain-hint" aria-hidden="true"><span class="hint-touch">toque nos chaveiros</span><span class="hint-mouse">clique nos chaveiros</span></p>
    <nav class="charm-nav" aria-label="Páginas">
      <a data-charm="coin" href="./sobre/">sobre</a>
      <a data-charm="phone" href="./projetos/">projetos</a>
      <a data-charm="notebook" href="./diario/">diário</a>
      <a data-charm="hello" href="./contato/">contato</a>
    </nav>
  </div>
</main>
"""
    extra = """<script type="module" src="./chain.js"></script>
"""
    page("index.html", "home", "Lucas Souza · Desenvolvimento e projetos",
         "Lucas Souza, dev júnior no Rio de Janeiro. Apps mobile e full stack, um diário de atualizações e os projetos Dialetto, Monologue, Sonata e Octa.",
         "./", "", main, extra)


def sobre():
    pontos = [
        ("01", "Mobile primeiro", "Apps que cabem no bolso: iPhone, Android e o que vier."),
        ("02", "Do começo ao fim", "Interface, API, banco e deploy no mesmo projeto."),
        ("03", "Infra própria", "VPS com Coolify, domínios e um celular antigo que virou servidor."),
        ("04", "IA dirigida", "Programo com agentes de IA: eu decido, reviso e testo."),
    ]
    rows = "".join(f'<li><span class="num">{n}</span><strong>{e(t)}</strong><span>{e(d)}</span></li>' for n, t, d in pontos)
    novo = ' target="_blank" rel="noopener"'
    estudos = "".join(
        f'<li><a href="{href}"{novo if href.startswith("http") else ""}><strong>{e(t)}</strong><span>{e(d)}</span><small>{e(s)}</small></a></li>'
        for href, t, d, s in ESTUDOS
    )
    main = f"""<main class="page about">
  <section class="about-hero">
    <div class="about-copy">
      <h1><span>Oi, eu sou o Lucas.</span> <span>Construo apps do começo ao fim,</span> <span>com foco em mobile.</span></h1>
      <ol class="about-points">{rows}</ol>
    </div>
    <figure class="about-portrait"><img src="../images/dither/avatar.png" width="240" height="240" alt="Retrato ilustrado de Lucas Souza"></figure>
  </section>

  <section class="block" id="estudos">
    <h2>Estudos</h2>
    <p class="lede">Full Stack Java na EBAC, com conclusão prevista em fevereiro de 2027. Os projetos do curso estão no meu GitHub.</p>
    <ul class="rows">{estudos}</ul>
  </section>

  <section class="block" id="infraestrutura">
    <h2>Infraestrutura</h2>
    <dl class="rows">
      <div><dt>VPS</dt><dd>Servidor Ubuntu na Hostinger com Coolify. Cada push no GitHub vira um deploy em Docker, com HTTPS automático.</dd></div>
      <div><dt>Celular servidor</dt><dd>Transformei um celular antigo num servidor que fica ligado em casa.</dd></div>
      <div><dt>Rede e domínios</dt><dd>Registrei o ponto.club e ligo cada subdomínio pelo DNS. Configuro CORS, variáveis de ambiente e acesso do GitHub só aos repositórios que cada serviço precisa.</dd></div>
      <div><dt>Nuvem</dt><dd>Cloudflare para domínios, Workers e R2. Fly.io no worker de áudio do Dialetto. Supabase, Neon, Render e Resend.</dd></div>
    </dl>
  </section>

  <section class="block" id="como-trabalho">
    <h2>Como trabalho</h2>
    <dl class="rows">
      <div><dt>Java e back-end</dt><dd>Java no Full Stack da EBAC. Supabase no Dialetto e uma API em Go no Octa.</dd></div>
      <div><dt>Interfaces e mobile</dt><dd>React, Svelte e TypeScript na web. Capacitor no Dialetto, no Sonata e no Cmovee, e React Native com módulos nativos em Swift no Monologue.</dd></div>
      <div><dt>Qualidade e entrega</dt><dd>Git, GitHub Actions e testes com Maestro, Cypress e React Testing Library. Agentes de IA fazem parte da implementação e da revisão.</dd></div>
      <div><dt>Antes do código</dt><dd>Trabalhei com comunicação visual, então penso no produto inteiro, não só na tela.</dd></div>
    </dl>
  </section>

  <section class="cta">
    <h2><span>Procuro minha primeira vaga</span> <span>como dev júnior.</span></h2>
    <div class="cta-links"><a class="pill" href="mailto:{EMAIL}?subject=Vaga">Vamos conversar</a><a class="pill pill-ghost" href="../projetos/">Ver projetos</a></div>
  </section>
</main>
"""
    page("sobre/index.html", "inner", "Sobre · Lucas Souza",
         "Quem é Lucas Souza: dev júnior no Rio de Janeiro, estudos na EBAC, infraestrutura própria e jeito de trabalhar.",
         "../", "sobre", main)


def projetos():
    cards = []
    for i, p in enumerate(PROJETOS, 1):
        href = p["href"]
        alvo = ' target="_blank" rel="noopener"' if p["externo"] else ""
        tags = "".join(f"<li>{e(t)}</li>" for t in p["tags"])
        tipo = "app no ar" if p["externo"] else "estudo de caso"
        cards.append(f"""    <li><a class="work-card" href="{href}"{alvo}>
      <span class="work-head"><span class="work-name">{e(p['nome'])}</span><span class="work-arrow" aria-hidden="true">↗</span></span>
      <span class="work-line">{e(p['frase'])}</span>
      <img src="../images/dither/{p['img']}.png" width="900" height="600" alt="{e(p['alt'])}" loading="lazy">
      <span class="work-foot"><ul>{tags}</ul><span class="work-case"><span>{tipo}</span> {i:02d}</span></span>
    </a></li>""")
    main = f"""<main class="page work">
  <div class="page-head"><h1>projetos.</h1><p>{len(PROJETOS):02d} projetos · 03 estudos de caso</p></div>
  <ul class="work-grid">
{chr(10).join(cards)}
  </ul>
</main>
"""
    page("projetos/index.html", "inner", "Projetos · Lucas Souza",
         "Projetos de Lucas Souza: Dialetto, Monologue, Cmovee, Sonata, Octa e Agent Kit.",
         "../", "projetos", main)


def diario(posts):
    entradas = []
    for post in posts:
        tags = "".join(f"<li>{e(t)}</li>" for t in post.get("tags", []))
        entradas.append(f"""    <li><article class="entry" id="{slug(post)}" lang="pt-BR">
      <time datetime="{post['data']}">{data_curta(post['data'])}</time>
      <div class="entry-body"><h2>{e(post['titulo'])}</h2><p>{e(post['texto'])}</p><ul class="entry-tags">{tags}</ul></div>
    </article></li>""")
    main = f"""<main class="page journal">
  <div class="page-head"><h1>diário.</h1><p><span>atualizações</span> {len(posts):02d}</p></div>
  <p class="lede">Um changelog da minha vida de dev: o que fiz, o que aprendi e o que mudou nos projetos.</p>
  <ol class="entries">
{chr(10).join(entradas)}
  </ol>
</main>
"""
    page("diario/index.html", "inner", "Diário · Lucas Souza",
         "O diário de Lucas Souza: atualizações curtas sobre projetos, estudos e a vida de dev.",
         "../", "diário", main)
    (DIST / "diario" / "posts.json").write_text(json.dumps(posts, ensure_ascii=False, indent=2) + "\n")


def contato():
    main = f"""<main class="page contact">
  <h1><span>Vamos</span> <span>conversar.</span></h1>
  <p class="lede">Procuro minha primeira vaga como dev júnior, em mobile ou full stack. Respondo rápido por e-mail ou pelo LinkedIn.</p>
  <ul class="contact-rows">
    <li><a href="mailto:{EMAIL}?subject=Vaga"><span>e-mail</span><strong>{EMAIL}</strong><span aria-hidden="true">↗</span></a></li>
    <li><a href="{LINKEDIN}" target="_blank" rel="noopener"><span>LinkedIn</span><strong>lucas-souza</strong><span aria-hidden="true">↗</span></a></li>
    <li><a href="{GITHUB}" target="_blank" rel="noopener"><span>GitHub</span><strong>lucasouzadev</strong><span aria-hidden="true">↗</span></a></li>
  </ul>
</main>
"""
    page("contato/index.html", "inner", "Contato · Lucas Souza",
         "Fale com Lucas Souza por e-mail, LinkedIn ou GitHub.", "../", "contato", main)


def main():
    posts = json.loads((ROOT / "conteudo" / "diario.json").read_text())
    posts.sort(key=lambda post: post["data"], reverse=True)
    inicio(posts)
    sobre()
    projetos()
    diario(posts)
    contato()
    print("páginas geradas:", 5, "· posts no diário:", len(posts))


if __name__ == "__main__":
    main()
