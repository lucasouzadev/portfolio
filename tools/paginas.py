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
    {"nome": "Dialetto", "frase": "Versionamento de projetos musicais.", "img": "dialetto-site.webp", "alt": "Página inicial do Dialetto",
     "tags": ["React", "TypeScript", "Supabase", "Capacitor"], "href": "dialetto/", "externo": False},
    {"nome": "Monologue", "frase": "Diário local-first para iPhone.", "img": "monologue.png", "alt": "Arte em pixels do Monologue: a estrela vermelha nascendo atrás de um morro florido",
     "tags": ["React Native", "TypeScript", "Swift", "SQLite"], "href": "monologue/", "externo": False},
    {"nome": "Cmovee", "frase": "Tarefas como missões num mapa.", "img": "cmovee.webp", "alt": "Bússola do Cmovee com o bairro em 3D",
     "tags": ["Svelte", "TypeScript", "Three.js", "Capacitor"], "href": "cmovee/", "externo": False},
    {"nome": "Sonata", "frase": "Um afinador que grava.", "img": "sonata.webp", "alt": "Tela do afinador do Sonata",
     "tags": ["Svelte", "TypeScript", "Capacitor", "Swift · Kotlin"], "href": "sonata/", "externo": False},
    {"nome": "Octa", "frase": "Biblioteca de vídeos feita só de links.", "img": "octa.webp", "alt": "Tela do Octa com a biblioteca de vídeos",
     "tags": ["Svelte", "TypeScript", "PWA", "Go"], "href": "octa/", "externo": False},
    {"nome": "Trilho", "frase": "Skills e hooks para organizar o trabalho de agentes de código.", "img": "agent-kit.png", "alt": "Identidade e etapas do Trilho · banner do repositório",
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
  <h1 class="visually-hidden">Lucas Souza, dev júnior. Faço apps para iPhone e Android com React Native e Capacitor.</h1>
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
        ("01", "Mobile", "React Native no Monologue e Capacitor no Dialetto, no Sonata e no Cmovee."),
        ("02", "Front e back", "Faço a interface, a API, o banco e o deploy. No Dialetto, o banco fica no Supabase e o áudio é processado num worker no Fly.io."),
        ("03", "Infra própria", "VPS com Coolify, domínios e um celular antigo que virou servidor de Minecraft."),
        ("04", "Agentes de IA", "Programo com agentes de IA. Eu escrevo o que precisa ser feito, eles implementam, e eu reviso e testo. Criei o Trilho para organizar isso."),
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
      <h1><span>Oi, eu sou o Lucas.</span> <span>Faço apps mobile e cuido também da API,</span> <span>do banco e do deploy.</span></h1>
      <ol class="about-points">{rows}</ol>
    </div>
    <figure class="about-portrait"><img src="../images/lucas-avatar.webp" width="256" height="256" alt="Ilustração de Lucas Souza"></figure>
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
      <div><dt>Celular servidor</dt><dd>Um celular antigo com Termux virou servidor de Minecraft Bedrock, com PowerNukkitX, para uns 10 amigos. O próximo passo é abrir para amigos de fora pela VPS, com lista de permitidos.</dd></div>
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
      <div><dt>Antes do código</dt><dd>Antes de programar, trabalhei com comunicação visual numa marca de roupas. Por isso também faço o design dos meus apps.</dd></div>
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
        tipo = "caso"
        cards.append(f"""    <li><a class="work-card" href="{href}"{alvo}>
      <span class="work-head"><span class="work-name">{e(p['nome'])}</span><span class="work-arrow" aria-hidden="true">↗</span></span>
      <span class="work-line">{e(p['frase'])}</span>
      <img src="../images/{p['img']}" width="900" height="450" alt="{e(p['alt'])}" loading="lazy">
      <span class="work-foot"><ul>{tags}</ul><span class="work-case"><span>{tipo}</span> {i:02d}</span></span>
    </a></li>""")
    main = f"""<main class="page work">
  <div class="page-head"><h1>projetos.</h1><p>{len(PROJETOS):02d} projetos</p></div>
  <ul class="work-grid">
{chr(10).join(cards)}
  </ul>
</main>
"""
    page("projetos/index.html", "inner", "Projetos · Lucas Souza",
         "Projetos de Lucas Souza: Dialetto, Monologue, Cmovee, Sonata, Octa e Trilho.",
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
  <p class="lede">Procuro minha primeira vaga como dev júnior, em mobile ou full stack. Pode me chamar por e-mail ou pelo LinkedIn.</p>
  <ul class="contact-rows">
    <li><a href="mailto:{EMAIL}?subject=Vaga"><span>e-mail</span><strong>{EMAIL}</strong><span aria-hidden="true">↗</span></a></li>
    <li><a href="{LINKEDIN}" target="_blank" rel="noopener"><span>LinkedIn</span><strong>lucas-souza</strong><span aria-hidden="true">↗</span></a></li>
    <li><a href="{GITHUB}" target="_blank" rel="noopener"><span>GitHub</span><strong>lucasouzadev</strong><span aria-hidden="true">↗</span></a></li>
  </ul>
</main>
"""
    page("contato/index.html", "inner", "Contato · Lucas Souza",
         "Fale com Lucas Souza por e-mail, LinkedIn ou GitHub.", "../", "contato", main)


CASOS = [
    {"slug": "dialetto", "nome": "Dialetto", "tipo": "Projeto independente · Web e mobile",
     "frase": "Um lugar para organizar projetos musicais, acompanhar versões de áudio e compartilhar trabalhos em andamento.",
     "hero": "dialetto-site.webp", "hero_alt": "Página inicial do Dialetto",
     "galeria": [("full", "dialetto.webp", "Projetos compartilhados no Dialetto, com capas e botões de tocar"),
                 ("phone", "telas/dialetto-m.webp", "Página inicial do Dialetto no celular")],
     "links": [("Abrir o Dialetto", "https://dialetto.club"), ("Builds e automações no GitHub", "https://github.com/lucasouzadev/dialetto-builds")],
     "proposta": "Uma música passa por várias versões até ficar pronta. No Dialetto, cada projeto guarda essas versões em ordem, e dá para compartilhar o que ainda está em andamento.",
     "participacao": "Fiz o Dialetto sozinho: a ideia, o design e o código. Uso agentes de IA para implementar, testar e revisar.",
     "reune": ["Projetos com faixas e várias versões de cada uma.", "Áudio que continua tocando com o celular bloqueado.", "Compartilhamento com outras pessoas, com atualização em tempo real.", "Widget com capa e controles, e regra de visibilidade: Privado, Convite ou Público."],
     "construcao": "Um só front em React atende web, PWA, iOS e Android via Capacitor. O back-end fica no Supabase, com regras de acesso no próprio banco, e um worker processa o áudio enviado.",
     "stack": [("React e TypeScript", "Interfaces web"), ("Capacitor", "Integração com iOS e Android"), ("Java", "Plugins nativos para áudio em segundo plano e arquivos compartilhados"), ("Node e ffmpeg", "Processamento de áudio"), ("Supabase", "Banco, autenticação, armazenamento e realtime"), ("Fly.io", "Worker de áudio")]},
    {"slug": "monologue", "nome": "Monologue", "tipo": "Projeto independente · Mobile",
     "frase": "Um diário local-first para iPhone: o que você escreve fica no aparelho, sem conta.",
     "hero": "monologue.png", "hero_alt": "Arte em pixels do Monologue: a estrela vermelha nascendo atrás de um morro florido", "pixel": True,
     "galeria": [("full", "monologue-motion.jpg", "Sequência de quadros do Monologue no iPhone, com notas em forma de conversa")],
     "links": [("Site do projeto", "https://monologo.ponto.club"), ("Builds e automações no GitHub", "https://github.com/lucasouzadev/monologue-builds")],
     "proposta": "O Monologue é um diário pessoal que funciona sem internet e sem conta. As entradas ficam no aparelho e podem ser reencontradas pelo calendário e pela busca.",
     "participacao": "Pensei o app, desenhei as telas e desenvolvo com agentes de IA. Testo no meu iPhone e tenho testes automáticos com o Maestro. O app sai na App Store entre janeiro e fevereiro de 2027.",
     "reune": ["Escrita, calendário e busca das entradas.", "Telas, menus e reconhecimento de texto nativos em Swift, além de widgets e extensão de compartilhamento.", "Armazenamento local em SQLite.", "Cartas com denunciar e bloquear, e uma cópia trancada do diário para ler no navegador."],
     "construcao": "A interface é feita em React Native com TypeScript, e as partes que precisam parecer do sistema são módulos nativos em Swift. Atualizações de JavaScript saem por OTA, separadas dos builds nativos.",
     "stack": [("React Native e TypeScript", "Interface mobile"), ("Swift", "Módulos nativos, widgets e extensão"), ("Expo e EAS Update", "Builds e atualizações OTA"), ("SQLite", "Armazenamento local"), ("Maestro", "Testes de ponta a ponta")]},
    {"slug": "cmovee", "nome": "Cmovee", "tipo": "Projeto independente · Mobile e web",
     "frase": "Tarefas como missões num mapa: uma bússola noturna com o bairro real em 3D aponta para onde cada missão está.",
     "hero": "cmovee.webp", "hero_alt": "Bússola do Cmovee com o bairro em 3D",
     "galeria": [("full", "telas/cmovee-desk.webp", "Boas-vindas do Cmovee no computador, com a bússola ao fundo"),
                 ("pair", "telas/cmovee-m1.webp", "Primeira tela de boas-vindas do Cmovee no celular", "telas/cmovee-m2.webp", "Tela de lugares e missões do Cmovee no celular")],
     "links": [("Abrir o Cmovee", "https://cmovee.ponto.club"), ("Código no GitHub", "https://github.com/lucasouzadev/cmovee")],
     "proposta": "Cada tarefa vira uma missão presa a um lugar. A bússola gira com o celular, mostra o bairro em 3D e aponta o caminho; ao chegar, a missão pode ser concluída e rende XP, nível e sequência de dias.",
     "participacao": "Defino a ideia, a interface e as regras do jogo, e desenvolvo com agentes de IA. Testo no iPhone o sensor de direção, o GPS e o mapa, e registro cada decisão no repositório.",
     "reune": ["Bússola com o bairro real em 3D, feito de prédios, ruas, água e parques do OpenStreetMap.", "Missões com lugar, prazo, prioridade e condições, guardadas no aparelho.", "Mapa expandido com pinos, rastro e linha até o destino.", "XP, nível, sequência de dias e conquistas calculados do histórico.", "Missões com hora para começar, com aviso no app e por e-mail."],
     "construcao": "Um só código em Svelte atende a web e, pelo Capacitor, iOS e Android. A cena 3D carrega depois da bússola, então o app responde na hora mesmo sem WebGL. O mapa vem de blocos servidos pelo meu próprio servidor, com cache no aparelho.",
     "stack": [("Svelte e TypeScript", "Interface e estado do app"), ("Three.js", "Bairro em 3D"), ("Capacitor", "iOS e Android"), ("OpenStreetMap", "Prédios, ruas e endereços"), ("Vitest", "Testes da lógica")]},
    {"slug": "sonata", "nome": "Sonata", "tipo": "Projeto independente · Mobile e web",
     "frase": "Um afinador que grava: mostra a nota e o quanto ela está fora, guarda o que você tocou e compara cada take com uma gravação de referência.",
     "hero": "sonata.webp", "hero_alt": "Tela do afinador do Sonata",
     "galeria": [("phone", "telas/sonata-m.webp", "Biblioteca de gravações do Sonata no celular")],
     "links": [("Abrir o Sonata", "https://sonata.ponto.club"), ("Código no GitHub", "https://github.com/lucasouzadev/sonata")],
     "proposta": "Afinar e gravar costumam ficar em apps separados. O Sonata junta os dois para estudantes e músicos: o afinador e a gravação são de uso livre, e quem quiser estudar uma melodia vê a evolução numa linha de progresso.",
     "participacao": "Defino o produto e a interface e desenvolvo com agentes de IA, seguindo o meu Trilho. Builds e testes rodam no GitHub Actions.",
     "reune": ["Afinador em tempo real, com a nota e os cents de diferença.", "Gravações guardadas no aparelho, sem conta e sem servidor.", "Projetos com gravação de referência, comparação nota a nota e linha de progresso.", "Interface que se adapta a celular, tablet e computador."],
     "construcao": "A interface é web, em Svelte com TypeScript, e vai para iOS e Android pelo Capacitor. A captura de áudio usa um plugin nativo em Swift e Kotlin, com o mesmo detector de nota nas três linguagens, para o afinador responder sem atraso.",
     "stack": [("Svelte e TypeScript", "Interface"), ("Capacitor", "iOS e Android"), ("Swift e Kotlin", "Captura de áudio nativa"), ("GitHub Actions", "Builds e testes"), ("Vercel", "Versão web")]},
    {"slug": "octa", "nome": "Octa", "tipo": "Projeto independente · Web",
     "frase": "Uma biblioteca de vídeos feita só de links: cole um link do YouTube, Shorts, Reels ou TikTok e ganhe um player.",
     "hero": "octa.webp", "hero_alt": "Tela do Octa com a biblioteca de vídeos",
     "galeria": [("pair", "telas/octa-m1.webp", "Biblioteca vazia do Octa no celular, com o botão para colar um link", "telas/octa-m2.webp", "Exemplo do Octa tocando um vídeo a partir de um link")],
     "links": [("Abrir o Octa", "https://octa.ponto.club"), ("Código no GitHub", "https://github.com/lucasouzadev/octa")],
     "proposta": "Não existe upload: o vídeo continua no player de origem, e o Octa organiza os links em coleções para assistir em sequência. A biblioteca fica no aparelho de quem usa, sem conta, e o app avisa quando um vídeo sai do ar.",
     "participacao": "Escolhi a stack para aprender Go e algo diferente do que já usava. Desenho a interface e desenvolvo com agentes de IA.",
     "reune": ["Coleções de vídeos a partir de links.", "YouTube, Shorts, Reels, TikTok e arquivos de vídeo no mesmo player.", "Coleções em 3D e aviso quando um link sai do ar.", "App instalável que guarda tudo no aparelho."],
     "construcao": "O front é um PWA em SvelteKit com TypeScript, publicado na Vercel, com a biblioteca guardada no IndexedDB. Uma API pequena em Go, sem estado, resolve os links e confere se continuam no ar.",
     "stack": [("SvelteKit e TypeScript", "PWA"), ("Threlte", "Coleções em 3D"), ("IndexedDB", "Biblioteca no aparelho"), ("Go", "API que resolve os links"), ("Vercel", "Front-end")]},
    {"slug": "agent-kit", "nome": "Trilho", "tipo": "Código aberto · Ferramentas para agentes",
     "frase": "Skills e hooks que organizam o trabalho de agentes de código, do entendimento da tarefa à verificação.",
     "hero": "agent-kit.png", "hero_alt": "Identidade e etapas do Trilho · banner do repositório",
     "links": [("Ver o Trilho no GitHub", "https://github.com/lucasouzadev/agent-kit-skill")],
     "proposta": "O Trilho (antes Agent Kit) nasceu do uso de agentes nos meus próprios projetos. São instruções e checagens que fazem o agente seguir um plano, corrigir os próprios erros pequenos e acompanhar o CI.",
     "participacao": "Criei o kit para os meus próprios projetos; o Sonata, por exemplo, é feito seguindo ele. Está no GitHub com documentação e instalação.",
     "reune": ["Fluxo de planejamento, implementação e verificação.", "Hooks para reforçar as etapas do processo.", "Acompanhamento de CI e documentação reutilizável."],
     "construcao": "O kit oferece integração como plugin do Claude Code e como skills para ferramentas que leem AGENTS.md, incluindo Codex e Cursor. Seu fluxo dá ao agente critérios para revisar a execução e acompanhar o resultado no CI.",
     "stack": [("Agent Skills", "Instruções reutilizáveis"), ("Hooks", "Verificações do fluxo"), ("AGENTS.md", "Contexto para ferramentas de código"), ("GitHub Actions", "Integração contínua")]},
    {"slug": "ebac-talks", "nome": "EBAC Talks", "tipo": "Estudo · Front-end", "estudo": True,
     "frase": "Landing page para um evento fictício, com contagem regressiva em JavaScript.",
     "hero": "estudos.png", "hero_alt": "Ilustração de uma esfera rosa, usada nos estudos",
     "links": [("Ver o código no GitHub", "https://github.com/lucasouzadev/Ebac_talks")],
     "proposta": "Um exercício de construção de página promocional que reúne informações de evento e uma contagem regressiva para sua data.",
     "participacao": "Desenvolvi o front-end como parte dos estudos na EBAC, trabalhando a estrutura da página, a apresentação do conteúdo e o comportamento do contador.",
     "reune": ["Apresentação de um evento fictício.", "Contagem regressiva em JavaScript.", "Organização de estilos e recursos de front-end."],
     "construcao": "O exercício conecta o tratamento de datas à atualização do conteúdo exibido na página. Ele também faz parte da minha prática com sites promocionais.",
     "stack": [("HTML", "Estrutura do conteúdo"), ("CSS", "Apresentação da página"), ("JavaScript", "Contagem regressiva")]},
]


def caso(c, anterior, proximo):
    """Página de projeto no esqueleto da referência (/wip): imagem grande, título, ficha em
    colunas e depois uma sequência de imagens intercalada com textos curtos."""
    up = "../../"
    pixel = ' class="is-pixel"' if c.get("pixel") else ""
    links = "".join(f'<a class="pill" href="{href}" target="_blank" rel="noopener">{e(label)} ↗</a>' for label, href in c["links"])
    stack = "".join(f"<li>{e(dt)}</li>" for dt, _ in c["stack"])
    reune = "".join(f"<li>{e(item)}</li>" for item in c["reune"])
    ferramentas = "".join(f"<li><strong>{e(dt)}</strong> {e(dd)}</li>" for dt, dd in c["stack"])

    def imagem(arquivo, alt):
        classe = ' class="is-phone"' if arquivo.startswith("telas/") and "-m" in arquivo else ""
        return f'<img{classe} src="{up}images/{arquivo}" alt="{e(alt)}" loading="lazy">'

    def bloco(item):
        tipo = item[0]
        if tipo == "pair":
            return f"""  <div class="case-pair"><figure class="case-media is-tall">{imagem(item[1], item[2])}</figure><figure class="case-media is-tall">{imagem(item[3], item[4])}</figure></div>
"""
        extra = " is-tall" if tipo == "phone" else ""
        return f"""  <figure class="case-media{extra}">{imagem(item[1], item[2])}</figure>
"""

    def texto(titulo, corpo):
        return f"""  <section class="case-text">
    <h3>{e(titulo)}</h3>
    {corpo}
  </section>
"""

    galeria = [bloco(item) for item in c.get("galeria", [])]
    textos = [texto("Minha participação", f"<p>{e(c['participacao'])}</p>"),
              texto("O que tem no app", f'<ul class="case-list">{reune}</ul>'),
              texto("Ferramentas", f'<ul class="case-tools">{ferramentas}</ul>')]
    # Imagem, texto, imagem, texto: o ritmo da referência. Sobrando texto, ele segue em sequência.
    corpo = ""
    for n, t in enumerate(textos):
        if n < len(galeria):
            corpo += galeria[n]
        corpo += t
    corpo += "".join(galeria[len(textos):])

    if c.get("estudo"):
        nav = f"""  <nav class="case-nav" aria-label="Projetos"><a href="{up}sobre/#estudos"><span>voltar aos</span> estudos</a><a href="{up}projetos/"><span>ver os</span> projetos</a></nav>
"""
    else:
        nav = f"""  <nav class="case-nav" aria-label="Projetos"><a href="../{anterior['slug']}/"><span>projeto anterior</span> {e(anterior['nome'])}</a><a href="../{proximo['slug']}/"><span>próximo projeto</span> {e(proximo['nome'])}</a></nav>
"""
    main = f"""<main class="page case">
  <figure class="case-hero"><img{pixel} src="{up}images/{c['hero']}" alt="{e(c['hero_alt'])}"></figure>
  <section class="case-intro" aria-label="{e(c['nome'])}">
    <h1>{e(c['nome'])}.</h1>
    <div class="case-lead"><p class="case-kind"><strong>Tipo</strong> <span>{e(c['tipo'])}</span></p><p class="case-phrase">{e(c['frase'])}</p></div>
    <div class="case-cols">
      <div><h2>Stack</h2><ul>{stack}</ul></div>
      <div><h2>A proposta</h2><p>{e(c['proposta'])}</p></div>
      <div><h2>Construção</h2><p>{e(c['construcao'])}</p></div>
    </div>
    <div class="case-links">{links}</div>
  </section>
{corpo}{nav}  <section class="cta">
    <h2><span>Procuro minha primeira vaga</span> <span>como dev júnior.</span></h2>
    <div class="cta-links"><a class="pill" href="mailto:{EMAIL}?subject=Vaga">Vamos conversar</a><a class="pill pill-ghost" href="{up}projetos/">Ver projetos</a></div>
  </section>
</main>
"""
    page(f"projetos/{c['slug']}/index.html", "inner", f"{c['nome']} · Lucas Souza", c["frase"], up, "projetos", main)


def casos():
    lista = [c for c in CASOS if not c.get("estudo")]
    for i, c in enumerate(CASOS):
        if c.get("estudo"):
            caso(c, None, None)
        else:
            j = lista.index(c)
            caso(c, lista[j - 1], lista[(j + 1) % len(lista)])


def main():
    posts = json.loads((ROOT / "conteudo" / "diario.json").read_text())
    posts.sort(key=lambda post: post["data"], reverse=True)
    inicio(posts)
    sobre()
    projetos()
    diario(posts)
    contato()
    casos()
    print("páginas geradas:", 5, "· posts no diário:", len(posts))


if __name__ == "__main__":
    main()
