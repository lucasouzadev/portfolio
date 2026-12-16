"""Traduções da página inicial e das páginas de projeto (dez. 2026).

Cada entrada: texto em português -> (en, es, ru, zh-Hans, ja).
Rode `python3 tools/traducoes.py` na raiz do repositório para regravar src/dist/locales/*.json.
As chaves antigas que o site não usa mais são removidas; as que continuam iguais mantêm a tradução antiga.
"""
import json
import pathlib

LANGS = ["en", "es", "ru", "zh-Hans", "ja"]
T = {
    "toque nos chaveiros": ("Tap the keychains", "Toca los llaveros", "Нажмите на брелоки", "点按钥匙扣", "キーホルダーをタップ"),
    "clique nos chaveiros": ("Click the keychains", "Haz clic en los llaveros", "Нажмите на брелоки", "点击钥匙扣", "キーホルダーをクリック"),
    "Abrir menu": ("Open menu", "Abrir menú", "Открыть меню", "打开菜单", "メニューを開く"),
    "Fechar menu": ("Close menu", "Cerrar menú", "Закрыть меню", "关闭菜单", "メニューを閉じる"),
    "Menu": ("Menu", "Menú", "Меню", "菜单", "メニュー"),
    "06 projetos · 03 estudos de caso": ("06 projects · 03 case studies", "06 proyectos · 03 casos de estudio", "06 проектов · 03 разбора", "06 个项目 · 03 个案例", "06 プロジェクト · 03 ケーススタディ"),
    "Projetos de Lucas Souza: Dialetto, Monologue, Cmovee, Sonata, Octa e Agent Kit.": (
        "Projects by Lucas Souza: Dialetto, Monologue, Cmovee, Sonata, Octa and Agent Kit.",
        "Proyectos de Lucas Souza: Dialetto, Monologue, Cmovee, Sonata, Octa y Agent Kit.",
        "Проекты Лукаса Соузы: Dialetto, Monologue, Cmovee, Sonata, Octa и Agent Kit.",
        "Lucas Souza 的项目：Dialetto、Monologue、Cmovee、Sonata、Octa 和 Agent Kit。",
        "Lucas Souza のプロジェクト：Dialetto、Monologue、Cmovee、Sonata、Octa、Agent Kit。"),
    "Servidor Ubuntu na Hostinger com Coolify. Cada push no GitHub vira um deploy em Docker, com HTTPS automático.": (
        "An Ubuntu server at Hostinger running Coolify. Every push to GitHub becomes a Docker deploy with automatic HTTPS.",
        "Servidor Ubuntu en Hostinger con Coolify. Cada push a GitHub se convierte en un deploy en Docker, con HTTPS automático.",
        "Сервер Ubuntu на Hostinger с Coolify. Каждый push в GitHub превращается в деплой в Docker с автоматическим HTTPS.",
        "Hostinger 上运行 Coolify 的 Ubuntu 服务器。每次推送到 GitHub 都会变成 Docker 部署，并自动启用 HTTPS。",
        "Hostinger 上の Coolify を使った Ubuntu サーバー。GitHub への push が、HTTPS 自動対応の Docker デプロイになります。"),
    "Java no Full Stack da EBAC. Supabase no Dialetto e uma API em Go no Octa.": (
        "Java in the EBAC Full Stack course. Supabase in Dialetto and a Go API in Octa.",
        "Java en el Full Stack de EBAC. Supabase en Dialetto y una API en Go en Octa.",
        "Java на курсе Full Stack в EBAC. Supabase в Dialetto и API на Go в Octa.",
        "在 EBAC 全栈课程中学习 Java。Dialetto 使用 Supabase，Octa 有一个 Go API。",
        "EBAC のフルスタック講座で Java。Dialetto では Supabase、Octa では Go の API。"),
    "Lucas Souza. Desenvolvimento full stack com foco em mobile. Conheça Dialetto, Monologue, Sonata, Octa e outros projetos.": (
        "Lucas Souza. Full-stack development with a focus on mobile. Discover Dialetto, Monologue, Sonata, Octa and more.",
        "Lucas Souza. Desarrollo full stack con enfoque en mobile. Conoce Dialetto, Monologue, Sonata, Octa y otros proyectos.",
        "Лукас Соуза. Full-stack-разработка с упором на мобильные приложения. Dialetto, Monologue, Sonata, Octa и другие проекты.",
        "Lucas Souza。专注移动端的全栈开发。了解 Dialetto、Monologue、Sonata、Octa 等项目。",
        "Lucas Souza。モバイルを中心としたフルスタック開発。Dialetto、Monologue、Sonata、Octa などのプロジェクト。"),
    "Lucas Souza · Desenvolvimento e projetos": (
        "Lucas Souza · Development and projects", "Lucas Souza · Desarrollo y proyectos",
        "Лукас Соуза · Разработка и проекты", "Lucas Souza · 开发与项目", "Lucas Souza · 開発とプロジェクト"),
    "Retrato ilustrado de Lucas Souza": (
        "Illustrated portrait of Lucas Souza", "Retrato ilustrado de Lucas Souza",
        "Иллюстрированный портрет Лукаса Соузы", "Lucas Souza 的插画肖像", "Lucas Souza のイラストの肖像"),
    "RJ, Brasil": ("RJ, Brazil", "RJ, Brasil", "Рио-де-Жанейро, Бразилия", "巴西里约热内卢", "ブラジル・リオデジャネイロ"),
    "Rio de Janeiro, Brasil": ("Rio de Janeiro, Brazil", "Río de Janeiro, Brasil", "Рио-де-Жанейро, Бразилия", "巴西里约热内卢", "ブラジル・リオデジャネイロ"),
    "Idioma": ("Language", "Idioma", "Язык", "语言", "言語"),
    "Aberto a vagas": ("Open to work", "Busco empleo", "Ищу работу", "正在求职", "求職中"),
    "Júnior · mobile e full stack": ("Junior · mobile and full stack", "Junior · mobile y full stack",
        "Junior · мобильная и full-stack-разработка", "初级 · 移动端与全栈", "ジュニア · モバイルとフルスタック"),
    "Desenvolvimento": ("Full-stack", "Desarrollo", "Full-stack-", "全栈", "フルスタック"),
    "full stack.": ("development.", "full stack.", "разработка.", "开发。", "開発。"),
    "Foco em mobile.": ("Focused on mobile.", "Enfoque en mobile.", "Упор на мобильные.", "专注移动端。", "モバイル中心。"),
    "Construo apps web e mobile, da interface aos dados. Meus projetos exploram música, escrita, coleções e ferramentas para quem desenvolve.": (
        "I build web and mobile apps, from the interface to the data. My projects explore music, writing, collections and tools for developers.",
        "Construyo apps web y mobile, de la interfaz a los datos. Mis proyectos exploran música, escritura, colecciones y herramientas para quienes desarrollan.",
        "Делаю веб- и мобильные приложения — от интерфейса до данных. Мои проекты — о музыке, письме, коллекциях и инструментах для разработчиков.",
        "我开发 Web 和移动应用，从界面到数据。我的项目涉及音乐、写作、收藏，以及面向开发者的工具。",
        "Web とモバイルのアプリを、インターフェースからデータまで作っています。音楽、文章、コレクション、開発者向けツールに取り組んでいます。"),
    "Entrar em contato": ("Get in touch", "Contactar", "Связаться", "联系我", "連絡する"),
    "Full Stack Java na EBAC · formação em andamento": (
        "Full Stack Java at EBAC · in progress", "Full Stack Java en EBAC · en curso",
        "Full Stack Java в EBAC · обучение продолжается", "EBAC Full Stack Java 课程 · 进行中", "EBAC の Full Stack Java コース · 受講中"),
    "Projetos selecionados": ("Selected projects", "Proyectos seleccionados", "Избранные проекты", "精选项目", "主なプロジェクト"),
    "Produtos próprios e ferramentas de desenvolvimento.": (
        "Independent products and developer tools.", "Productos propios y herramientas de desarrollo.",
        "Собственные продукты и инструменты для разработки.", "独立产品与开发工具。", "自主プロダクトと開発ツール。"),
    "Conhecer o Dialetto": ("Discover Dialetto", "Conocer Dialetto", "О Dialetto", "了解 Dialetto", "Dialetto を見る"),
    "Página inicial do Dialetto com o título do produto e a bancada de projetos musicais": (
        "Dialetto home page with the product headline and the music project bench",
        "Página de inicio de Dialetto con el título del producto y el banco de proyectos musicales",
        "Главная страница Dialetto с заголовком и рабочим столом музыкальных проектов",
        "Dialetto 首页，展示产品标题和音乐项目工作台", "Dialetto のトップページ。見出しと音楽プロジェクトの作業台"),
    "Versionamento de projetos musicais.": (
        "Version control for music projects.", "Control de versiones para proyectos musicales.",
        "Версии музыкальных проектов.", "音乐项目的版本管理。", "音楽プロジェクトのバージョン管理。"),
    "Organização de projetos, versões de áudio e compartilhamento de trabalhos em andamento. No ar desde agosto de 2026.": (
        "Organize projects, track audio versions and share work in progress. Live since August 2026.",
        "Organiza proyectos, sigue versiones de audio y comparte trabajos en curso. En línea desde agosto de 2026.",
        "Проекты, версии аудио и общий доступ к незавершённой работе. Работает с августа 2026 года.",
        "整理项目、追踪音频版本并分享进行中的作品。自 2026 年 8 月上线。",
        "プロジェクト整理、音源のバージョン管理、制作中の作品の共有。2026 年 8 月から公開中。"),
    "Minha atuação": ("My role", "Mi papel", "Моя роль", "我的角色", "担当"),
    "Concepção e desenvolvimento full stack": (
        "Product design and full-stack development", "Concepción y desarrollo full stack",
        "Идея продукта и full-stack-разработка", "产品构思与全栈开发", "企画とフルスタック開発"),
    "Construção": ("Built with", "Construcción", "Технологии", "技术实现", "構成"),
    "Explorar o projeto": ("Explore project", "Explorar el proyecto", "Подробнее о проекте", "查看项目", "プロジェクトを見る"),
    "Abrir o app": ("Open the app", "Abrir la app", "Открыть приложение", "打开应用", "アプリを開く"),
    "Conhecer o Monologue": ("Discover Monologue", "Conocer Monologue", "О Monologue", "了解 Monologue", "Monologue を見る"),
    "Arte em pixels do Monologue: a estrela vermelha nascendo atrás de um morro florido": (
        "Monologue pixel art: the red star rising behind a flowery hill",
        "Pixel art de Monologue: la estrella roja saliendo detrás de una colina florida",
        "Пиксель-арт Monologue: красная звезда восходит за цветущим холмом",
        "Monologue 像素画：红色星星从开满花的山丘后升起", "Monologue のピクセルアート：花の丘の向こうに昇る赤い星"),
    "Diário local-first para iPhone.": (
        "A local-first journal for iPhone.", "Diario local-first para iPhone.",
        "Локальный дневник для iPhone.", "本地优先的 iPhone 日记。", "iPhone 向けローカルファーストの日記。"),
    "O que você escreve fica no aparelho, sem conta. Calendário, busca, widgets e módulos nativos em Swift.": (
        "What you write stays on the device, with no account. Calendar, search, widgets and native Swift modules.",
        "Lo que escribes se queda en el dispositivo, sin cuenta. Calendario, búsqueda, widgets y módulos nativos en Swift.",
        "Всё написанное остаётся на устройстве, без аккаунта. Календарь, поиск, виджеты и нативные модули на Swift.",
        "写下的内容只保存在设备上，无需账号。日历、搜索、小组件和 Swift 原生模块。",
        "書いた内容は端末に残り、アカウントは不要。カレンダー、検索、ウィジェット、Swift のネイティブモジュール。"),
    "Site": ("Website", "Sitio", "Сайт", "网站", "サイト"),
    "Abrir o Sonata": ("Open Sonata", "Abrir Sonata", "Открыть Sonata", "打开 Sonata", "Sonata を開く"),
    "Sonata no computador com a biblioteca de gravações e a roda cromática do afinador": (
        "Sonata on desktop with the recording library and the tuner's chromatic wheel",
        "Sonata en el ordenador con la biblioteca de grabaciones y la rueda cromática del afinador",
        "Sonata на компьютере: библиотека записей и хроматический круг тюнера",
        "电脑上的 Sonata：录音库和调音器的半音轮", "パソコン版 Sonata：録音ライブラリとチューナーのクロマチックホイール"),
    "Um afinador que grava.": ("A tuner that records.", "Un afinador que graba.", "Тюнер, который записывает.", "会录音的调音器。", "録音できるチューナー。"),
    "Mostra a nota e quantos cents ela está fora, guarda as gravações no aparelho e compara cada take com uma referência, nota a nota.": (
        "Shows the note and how many cents it is off, keeps recordings on the device and compares each take with a reference, note by note.",
        "Muestra la nota y cuántos cents está desafinada, guarda las grabaciones en el dispositivo y compara cada toma con una referencia, nota por nota.",
        "Показывает ноту и отклонение в центах, хранит записи на устройстве и сравнивает каждый дубль с эталоном нота за нотой.",
        "显示音符及偏差的音分数，将录音保存在设备上，并逐音将每次录音与参考对比。",
        "音名と何セントずれているかを表示し、録音を端末に保存。各テイクをお手本と 1 音ずつ比較します。"),
    "Código": ("Code", "Código", "Код", "代码", "コード"),
    "Abrir o Octa": ("Open Octa", "Abrir Octa", "Открыть Octa", "打开 Octa", "Octa を開く"),
    "Octa no computador mostrando uma coleção de vídeos empilhados em 3D": (
        "Octa on desktop showing a collection of videos stacked in 3D",
        "Octa en el ordenador mostrando una colección de vídeos apilados en 3D",
        "Octa на компьютере: коллекция видео, сложенная в 3D-стопку",
        "电脑上的 Octa：以 3D 堆叠展示的视频合集", "パソコン版 Octa：3D で重なった動画コレクション"),
    "Biblioteca de vídeos feita só de links.": (
        "A video library made only of links.", "Biblioteca de vídeos hecha solo de enlaces.",
        "Видеотека только из ссылок.", "只由链接组成的视频库。", "リンクだけでできた動画ライブラリ。"),
    "Cole um link do YouTube, Shorts, Reels ou TikTok e ganhe um player. A biblioteca fica no aparelho e pode ser instalada como app.": (
        "Paste a YouTube, Shorts, Reels or TikTok link and get a player. The library stays on the device and can be installed as an app.",
        "Pega un enlace de YouTube, Shorts, Reels o TikTok y obtén un reproductor. La biblioteca se queda en el dispositivo y se puede instalar como app.",
        "Вставьте ссылку на YouTube, Shorts, Reels или TikTok — и получите плеер. Библиотека хранится на устройстве и ставится как приложение.",
        "粘贴 YouTube、Shorts、Reels 或 TikTok 链接即可获得播放器。视频库保存在设备上，可安装为应用。",
        "YouTube、Shorts、Reels、TikTok のリンクを貼るとプレーヤーに。ライブラリは端末に保存され、アプリとしてインストールできます。"),
    "Abrir o Cmovee": ("Open Cmovee", "Abrir Cmovee", "Открыть Cmovee", "打开 Cmovee", "Cmovee を開く"),
    "Bússola do Cmovee, que aponta para onde estão as missões": (
        "Cmovee's compass, pointing to where the missions are", "Brújula de Cmovee, que apunta hacia las misiones",
        "Компас Cmovee указывает, где находятся миссии", "Cmovee 的指南针，指向任务所在位置", "ミッションの場所を指す Cmovee のコンパス"),
    "Tarefas como missões num mapa.": (
        "Tasks as missions on a map.", "Tareas como misiones en un mapa.", "Задачи как миссии на карте.", "把任务变成地图上的关卡。", "タスクを地図上のミッションに。"),
    "Uma bússola aponta para onde cada missão está, com níveis, conquistas e uma cidade em 3D.": (
        "A compass points to where each mission is, with levels, achievements and a 3D city.",
        "Una brújula apunta hacia cada misión, con niveles, logros y una ciudad en 3D.",
        "Компас указывает на каждую миссию; есть уровни, достижения и 3D-город.",
        "指南针指向每个任务的位置，还有等级、成就和 3D 城市。",
        "コンパスが各ミッションの方向を示し、レベル、実績、3D の街もあります。"),
    "Abrir a Minha bancada": ("Open Minha bancada", "Abrir Minha bancada", "Открыть Minha bancada", "打开 Minha bancada", "Minha bancada を開く"),
    "Minha bancada com uma caixa de deck em 3D e o painel com o valor estimado das cartas": (
        "Minha bancada with a 3D deck box and the panel showing the cards' estimated value",
        "Minha bancada con una caja de mazo en 3D y el panel con el valor estimado de las cartas",
        "Minha bancada: 3D-коробка для колоды и панель с оценкой стоимости карт",
        "Minha bancada：3D 卡盒和显示卡牌估值的面板", "Minha bancada：3D のデッキケースとカードの推定価格パネル"),
    "Minha bancada": ("Minha bancada", "Minha bancada", "Minha bancada", "Minha bancada", "Minha bancada"),
    "Coleção de cartas em 3D, com API em Java.": (
        "A 3D card collection with a Java API.", "Colección de cartas en 3D, con API en Java.",
        "3D-коллекция карт с API на Java.", "带 Java API 的 3D 卡牌收藏。", "Java API を備えた 3D カードコレクション。"),
    "Caixas de deck numa bancada 3D, com o valor de cada uma calculado pelos preços do dia numa API Spring Boot que roda na minha própria VPS.": (
        "Deck boxes on a 3D bench, each valued with daily prices by a Spring Boot API running on my own VPS.",
        "Cajas de mazo en un banco 3D, con el valor de cada una calculado con precios del día por una API Spring Boot que corre en mi propio VPS.",
        "Коробки колод на 3D-столе; стоимость каждой считается по ежедневным ценам в API на Spring Boot на моём собственном VPS.",
        "3D 工作台上的卡盒，每个卡盒的价值由运行在我自己 VPS 上的 Spring Boot API 按当日价格计算。",
        "3D の作業台に並ぶデッキケース。各ケースの価値は、自前の VPS で動く Spring Boot API が当日の価格で計算します。"),
    "Conhecer o Agent Kit": ("Discover Agent Kit", "Conocer Agent Kit", "Об Agent Kit", "了解 Agent Kit", "Agent Kit を見る"),
    "Banner oficial do Agent Kit com suas etapas de trabalho para agentes de código": (
        "Official Agent Kit banner showing the workflow for coding agents",
        "Banner oficial de Agent Kit con sus etapas de trabajo para agentes de código",
        "Официальный баннер Agent Kit с этапами работы для агентов кода",
        "Agent Kit 官方横幅，展示编码代理的工作流程", "コーディングエージェントの作業手順を示す Agent Kit の公式バナー"),
    "Um processo verificável para agentes de código.": (
        "A verifiable workflow for coding agents.", "Un proceso verificable para agentes de código.",
        "Проверяемый процесс для агентов кода.", "面向编码代理的可验证流程。", "コーディングエージェントのための検証可能なプロセス。"),
    "Skills, hooks e documentação para organizar planejamento, implementação, revisão e acompanhamento do CI.": (
        "Skills, hooks and documentation for planning, implementation, review and CI monitoring.",
        "Skills, hooks y documentación para organizar la planificación, la implementación, la revisión y el seguimiento del CI.",
        "Skills, hooks и документация для планирования, реализации, ревью и контроля CI.",
        "用于规划、实现、审查和跟踪 CI 的 skills、hooks 和文档。",
        "計画、実装、レビュー、CI の確認を整理する Skills、Hooks、ドキュメント。"),
    "Estudos": ("Studies", "Estudios", "Учебные проекты", "学习项目", "学習"),
    "Landing page de evento com contagem regressiva em JavaScript.": (
        "Event landing page with a JavaScript countdown.", "Landing page de evento con cuenta regresiva en JavaScript.",
        "Лендинг мероприятия с обратным отсчётом на JavaScript.", "带 JavaScript 倒计时的活动落地页。", "JavaScript のカウントダウン付きイベント LP。"),
    "Estudo de front-end": ("Front-end study", "Estudio de front-end", "Фронтенд", "前端练习", "フロントエンドの学習"),
    "Exploração, busca e apresentação de um catálogo de cartas.": (
        "Browse, search and display a trading card catalog.", "Exploración, búsqueda y presentación de un catálogo de cartas.",
        "Просмотр, поиск и показ каталога карт.", "浏览、搜索和展示卡牌目录。", "カードカタログの閲覧・検索・表示。"),
    "Projeto de estudo": ("Study project", "Proyecto de estudio", "Учебный проект", "学习项目", "学習プロジェクト"),
    "Como trabalho": ("How I work", "Cómo trabajo", "Как я работаю", "我的工作方式", "仕事の進め方"),
    "Java e back-end": ("Java and back end", "Java y back-end", "Java и бэкенд", "Java 与后端", "Java とバックエンド"),
    "Java, Spring Boot e PostgreSQL na API da Minha bancada, publicada com Docker numa VPS com Coolify. Supabase no Dialetto e uma API em Go no Octa.": (
        "Java, Spring Boot and PostgreSQL in the Minha bancada API, deployed with Docker on a VPS with Coolify. Supabase in Dialetto and a Go API in Octa.",
        "Java, Spring Boot y PostgreSQL en la API de Minha bancada, publicada con Docker en un VPS con Coolify. Supabase en Dialetto y una API en Go en Octa.",
        "Java, Spring Boot и PostgreSQL в API Minha bancada, развёрнутом в Docker на VPS с Coolify. Supabase в Dialetto и API на Go в Octa.",
        "Minha bancada 的 API 使用 Java、Spring Boot 和 PostgreSQL，通过 Docker 部署在装有 Coolify 的 VPS 上。Dialetto 使用 Supabase，Octa 有 Go 编写的 API。",
        "Minha bancada の API は Java、Spring Boot、PostgreSQL で作り、Coolify を入れた VPS に Docker でデプロイ。Dialetto では Supabase、Octa では Go の API。"),
    "Interfaces e mobile": ("Interfaces and mobile", "Interfaces y mobile", "Интерфейсы и мобильная разработка", "界面与移动端", "インターフェースとモバイル"),
    "React, Svelte e TypeScript na web. Capacitor no Dialetto, no Sonata e no Cmovee, e React Native com módulos nativos em Swift no Monologue.": (
        "React, Svelte and TypeScript on the web. Capacitor in Dialetto, Sonata and Cmovee, and React Native with native Swift modules in Monologue.",
        "React, Svelte y TypeScript en la web. Capacitor en Dialetto, Sonata y Cmovee, y React Native con módulos nativos en Swift en Monologue.",
        "React, Svelte и TypeScript в вебе. Capacitor в Dialetto, Sonata и Cmovee, React Native с нативными модулями на Swift в Monologue.",
        "Web 端使用 React、Svelte 和 TypeScript。Dialetto、Sonata 和 Cmovee 使用 Capacitor，Monologue 使用 React Native 和 Swift 原生模块。",
        "Web では React、Svelte、TypeScript。Dialetto、Sonata、Cmovee では Capacitor、Monologue では React Native と Swift のネイティブモジュール。"),
    "Qualidade e entrega": ("Quality and delivery", "Calidad y entrega", "Качество и выпуск", "质量与交付", "品質とリリース"),
    "Git, GitHub Actions e testes com Maestro, Cypress e React Testing Library. Agentes de IA fazem parte do meu processo de implementação e revisão.": (
        "Git, GitHub Actions and testing with Maestro, Cypress and React Testing Library. AI agents are part of my implementation and review process.",
        "Git, GitHub Actions y pruebas con Maestro, Cypress y React Testing Library. Los agentes de IA forman parte de mi proceso de implementación y revisión.",
        "Git, GitHub Actions и тесты на Maestro, Cypress и React Testing Library. ИИ-агенты — часть моего процесса реализации и ревью.",
        "Git、GitHub Actions，以及使用 Maestro、Cypress 和 React Testing Library 的测试。AI 代理是我实现与审查流程的一部分。",
        "Git、GitHub Actions、Maestro・Cypress・React Testing Library でのテスト。AI エージェントは実装とレビューの一部です。"),
    "Atividade no GitHub": ("GitHub activity", "Actividad en GitHub", "Активность на GitHub", "GitHub 活动", "GitHub のアクティビティ"),
    "Ver perfil": ("View profile", "Ver perfil", "Профиль", "查看主页", "プロフィールを見る"),
    "Visualização das contribuições": ("Contribution view", "Vista de las contribuciones", "Вид вкладов", "贡献视图", "コントリビューションの表示"),
    "Plano": ("Flat", "Plano", "Плоско", "平面", "平面"),
    "Calendário de contribuições dos últimos 12 meses": (
        "Contribution calendar for the last 12 months", "Calendario de contribuciones de los últimos 12 meses",
        "Календарь вкладов за последние 12 месяцев", "过去 12 个月的贡献日历", "過去 12 か月のコントリビューション"),
    "Calendário de contribuições": ("Contribution calendar", "Calendario de contribuciones", "Календарь вкладов", "贡献日历", "コントリビューションカレンダー"),
    "Calendário indisponível no momento. Consulte o perfil para ver as contribuições.": (
        "Calendar unavailable. Visit the profile to see contributions.", "Calendario no disponible. Consulta el perfil para ver las contribuciones.",
        "Календарь сейчас недоступен. Вклады можно посмотреть в профиле.", "日历暂不可用。请访问主页查看贡献。", "カレンダーを表示できません。プロフィールでご確認ください。"),
    "Menos a mais contribuições": ("From fewer to more contributions", "De menos a más contribuciones", "От меньшего к большему числу вкладов", "贡献由少到多", "少ない順から多い順"),
    "Menos": ("Less", "Menos", "Меньше", "少", "少"),
    "Mais": ("More", "Más", "Больше", "多", "多"),
    "Formação": ("Education", "Formación", "Образование", "教育背景", "学歴"),
    "Desenvolvedor Full Stack Java": ("Full Stack Java Developer", "Desarrollador Full Stack Java", "Full Stack Java-разработчик", "Java 全栈开发", "Java フルスタック開発者"),
    "EBAC · em andamento": ("EBAC · in progress", "EBAC · en curso", "EBAC · в процессе", "EBAC · 进行中", "EBAC · 受講中"),
    "Conclusão prevista em fevereiro de 2027": ("Expected completion in February 2027", "Finalización prevista en febrero de 2027",
        "Окончание — февраль 2027 года", "预计 2027 年 2 月完成", "2027 年 2 月修了予定"),
    "Profissão: TI do Zero ao Pro": ("IT: From Beginner to Pro", "Profesión: TI de cero a pro", "Профессия: IT с нуля до профи", "职业课程：IT 从零到专业", "IT 入門からプロまで"),
    "EBAC · certificado de participação · fevereiro de 2025": (
        "EBAC · certificate of participation · February 2025", "EBAC · certificado de participación · febrero de 2025",
        "EBAC · сертификат участника · февраль 2025", "EBAC · 结业证书 · 2025 年 2 月", "EBAC · 受講証明書 · 2025 年 2 月"),
    "Formações complementares": ("Additional education", "Formación complementaria", "Дополнительное обучение", "其他培训", "その他の学習"),
    "Administração · Mudes · 2024": ("Business Administration · Mudes · 2024", "Administración · Mudes · 2024", "Администрирование · Mudes · 2024", "行政管理 · Mudes · 2024", "経営管理 · Mudes · 2024"),
    "Gestão e Qualidade · Espro · 2022": ("Management and Quality · Espro · 2022", "Gestión y Calidad · Espro · 2022", "Управление и качество · Espro · 2022", "管理与质量 · Espro · 2022", "マネジメントと品質 · Espro · 2022"),
    "Informática Avançada · OnByte · 2018": ("Advanced Computing · OnByte · 2018", "Informática Avanzada · OnByte · 2018", "Продвинутая информатика · OnByte · 2018", "高级计算机应用 · OnByte · 2018", "上級コンピューター · OnByte · 2018"),
    "Procurando a primeira vaga": ("Looking for my first role", "Busco mi primer empleo", "Ищу первую работу", "寻找第一份工作", "最初の仕事を探しています"),
    "Busco minha primeira vaga como desenvolvedor júnior, de preferência em mobile ou full stack.": (
        "I'm looking for my first junior developer role, ideally in mobile or full stack.",
        "Busco mi primer empleo como desarrollador junior, preferiblemente en mobile o full stack.",
        "Ищу первую работу младшим разработчиком, лучше всего в мобильной или full-stack-разработке.",
        "我正在寻找第一份初级开发工作，优先考虑移动端或全栈方向。",
        "ジュニア開発者としての最初の仕事を探しています。モバイルかフルスタックを希望しています。"),
    "Minha experiência em comunicação visual ajuda a conectar a apresentação do produto ao que o negócio precisa comunicar.": (
        "My background in visual communication helps me align how a product is presented with what the business needs to say.",
        "Mi experiencia en comunicación visual ayuda a conectar la presentación del producto con lo que el negocio necesita comunicar.",
        "Опыт в визуальных коммуникациях помогает связать подачу продукта с тем, что нужно донести бизнесу.",
        "我的视觉传达经验有助于让产品呈现与业务想传达的信息保持一致。",
        "ビジュアルコミュニケーションの経験を、プロダクトの見せ方とビジネスが伝えたいことをつなぐのに生かしています。"),
    "Conversar sobre uma vaga": ("Talk about a role", "Hablar sobre una vacante", "Обсудить вакансию", "聊聊职位", "求人について話す"),
    "Contato": ("Contact", "Contacto", "Контакты", "联系方式", "連絡先"),
    "E-mail": ("Email", "Correo", "Почта", "邮箱", "メール"),
    # Páginas de projeto (textos novos ou alterados).
    "Página inicial do Dialetto": ("Dialetto home page", "Página de inicio de Dialetto", "Главная страница Dialetto", "Dialetto 首页", "Dialetto のトップページ"),
    "Página inicial do Dialetto · abra a imagem para ampliar": (
        "Dialetto home page · open the image to enlarge", "Página de inicio de Dialetto · abre la imagen para ampliarla",
        "Главная страница Dialetto · откройте изображение, чтобы увеличить", "Dialetto 首页 · 打开图片可放大", "Dialetto のトップページ · 画像を開くと拡大できます"),
    "Um só front em React atende web, PWA, iOS e Android via Capacitor. O back-end fica no Supabase, com regras de acesso no próprio banco, e um worker processa o áudio enviado.": (
        "A single React front end serves web, PWA, iOS and Android through Capacitor. The back end runs on Supabase, with access rules in the database itself, and a worker processes uploaded audio.",
        "Un solo front en React sirve web, PWA, iOS y Android con Capacitor. El back-end está en Supabase, con reglas de acceso en la propia base de datos, y un worker procesa el audio subido.",
        "Один фронтенд на React работает в вебе, как PWA, на iOS и Android через Capacitor. Бэкенд — Supabase с правилами доступа в самой базе, а воркер обрабатывает загруженное аудио.",
        "同一套 React 前端通过 Capacitor 覆盖 Web、PWA、iOS 和 Android。后端基于 Supabase，访问规则写在数据库中，由一个 worker 处理上传的音频。",
        "React のフロントエンド 1 つで、Capacitor を通じて Web、PWA、iOS、Android に対応。バックエンドは Supabase で、アクセス制御はデータベース側に置き、アップロードされた音声は worker が処理します。"),
    "Plugins nativos para áudio em segundo plano e arquivos compartilhados": (
        "Native plugins for background audio and shared files", "Plugins nativos para audio en segundo plano y archivos compartidos",
        "Нативные плагины для фонового аудио и общих файлов", "用于后台音频和分享文件的原生插件", "バックグラウンド再生と共有ファイル用のネイティブプラグイン"),
    "Node e ffmpeg": ("Node and ffmpeg", "Node y ffmpeg", "Node и ffmpeg", "Node 与 ffmpeg", "Node と ffmpeg"),
    "Processamento de áudio": ("Audio processing", "Procesamiento de audio", "Обработка аудио", "音频处理", "音声処理"),
    "Worker de áudio": ("Audio worker", "Worker de audio", "Аудиоворкер", "音频 worker", "音声 worker"),
    "Um diário local-first para iPhone: o que você escreve fica no aparelho, sem conta.": (
        "A local-first journal for iPhone: what you write stays on the device, with no account.",
        "Un diario local-first para iPhone: lo que escribes se queda en el dispositivo, sin cuenta.",
        "Локальный дневник для iPhone: всё написанное остаётся на устройстве, без аккаунта.",
        "本地优先的 iPhone 日记：写下的内容只保存在设备上，无需账号。",
        "iPhone 向けローカルファーストの日記。書いた内容は端末に残り、アカウントは不要です。"),
    "Arte em pixels do site do Monologue · abra a imagem para ampliar": (
        "Pixel art from the Monologue website · open the image to enlarge", "Pixel art del sitio de Monologue · abre la imagen para ampliarla",
        "Пиксель-арт с сайта Monologue · откройте изображение, чтобы увеличить", "Monologue 网站上的像素画 · 打开图片可放大", "Monologue サイトのピクセルアート · 画像を開くと拡大できます"),
    "O Monologue é um diário pessoal que funciona sem internet e sem conta. As entradas ficam no aparelho e podem ser reencontradas pelo calendário e pela busca.": (
        "Monologue is a personal journal that works offline and without an account. Entries stay on the device and can be found again through the calendar and search.",
        "Monologue es un diario personal que funciona sin internet y sin cuenta. Las entradas se quedan en el dispositivo y se encuentran por el calendario y la búsqueda.",
        "Monologue — личный дневник, который работает без интернета и без аккаунта. Записи хранятся на устройстве, их можно найти через календарь и поиск.",
        "Monologue 是一款无需联网、无需账号的个人日记。条目保存在设备上，可通过日历和搜索再次找到。",
        "Monologue はオフラインでもアカウントなしでも使える個人の日記です。記録は端末に残り、カレンダーと検索で見つけられます。"),
    "Escrita, calendário e busca das entradas.": (
        "Writing, calendar and search for entries.", "Escritura, calendario y búsqueda de entradas.",
        "Письмо, календарь и поиск по записям.", "撰写、日历和条目搜索。", "執筆、カレンダー、記録の検索。"),
    "Telas, menus e reconhecimento de texto nativos em Swift, além de widgets e extensão de compartilhamento.": (
        "Native Swift screens, menus and text recognition, plus widgets and a share extension.",
        "Pantallas, menús y reconocimiento de texto nativos en Swift, además de widgets y extensión para compartir.",
        "Нативные экраны, меню и распознавание текста на Swift, а также виджеты и расширение «Поделиться».",
        "Swift 原生界面、菜单和文字识别，以及小组件和分享扩展。",
        "Swift のネイティブ画面、メニュー、文字認識に加え、ウィジェットと共有拡張。"),
    "Armazenamento local em SQLite.": ("Local storage with SQLite.", "Almacenamiento local en SQLite.", "Локальное хранение в SQLite.", "使用 SQLite 本地存储。", "SQLite によるローカル保存。"),
    "A interface é feita em React Native com TypeScript, e as partes que precisam parecer do sistema são módulos nativos em Swift. Atualizações de JavaScript saem por OTA, separadas dos builds nativos.": (
        "The interface is built with React Native and TypeScript, and the parts that need to feel like the system are native Swift modules. JavaScript updates ship over the air, separate from native builds.",
        "La interfaz está hecha en React Native con TypeScript, y las partes que deben sentirse del sistema son módulos nativos en Swift. Las actualizaciones de JavaScript salen por OTA, separadas de los builds nativos.",
        "Интерфейс сделан на React Native и TypeScript, а части, которые должны выглядеть системными, — нативные модули на Swift. Обновления JavaScript выходят по воздуху, отдельно от нативных сборок.",
        "界面使用 React Native 和 TypeScript 构建，需要具备系统原生质感的部分则是 Swift 原生模块。JavaScript 更新通过 OTA 发布，与原生构建分开。",
        "画面は React Native と TypeScript で作り、システムらしさが必要な部分は Swift のネイティブモジュールです。JavaScript の更新はネイティブビルドとは別に OTA で配信します。"),
    "Módulos nativos, widgets e extensão": ("Native modules, widgets and extension", "Módulos nativos, widgets y extensión", "Нативные модули, виджеты и расширение", "原生模块、小组件和扩展", "ネイティブモジュール、ウィジェット、拡張機能"),
    "Expo e EAS Update": ("Expo and EAS Update", "Expo y EAS Update", "Expo и EAS Update", "Expo 与 EAS Update", "Expo と EAS Update"),
    "Builds e atualizações OTA": ("Builds and OTA updates", "Builds y actualizaciones OTA", "Сборки и OTA-обновления", "构建与 OTA 更新", "ビルドと OTA 更新"),
    # Estudos (dez. 2026): EBAC e infraestrutura.
    "EBAC · Full Stack Java": ("EBAC · Full Stack Java", "EBAC · Full Stack Java", "EBAC · Full Stack Java", "EBAC · Java 全栈", "EBAC · Java フルスタック"),
    "Exercícios e projetos do curso, publicados no meu GitHub.": (
        "Course exercises and projects, published on my GitHub.", "Ejercicios y proyectos del curso, publicados en mi GitHub.",
        "Упражнения и проекты курса на моём GitHub.", "课程练习与项目，发布在我的 GitHub 上。", "講座の課題とプロジェクト。GitHub で公開しています。"),
    "Landing page com contagem regressiva": ("Landing page with a countdown", "Landing page con cuenta regresiva",
        "Лендинг с обратным отсчётом", "带倒计时的落地页", "カウントダウン付きのランディングページ"),
    "Calculadora de médias": ("Grade average calculator", "Calculadora de promedios", "Калькулятор средних оценок", "平均分计算器", "平均点計算機"),
    "Notas, média e aprovação": ("Grades, average and pass or fail", "Notas, promedio y aprobación",
        "Оценки, средний балл и итог", "成绩、平均分与是否通过", "成績、平均点、合否"),
    "Depósitos numa conta bancária": ("Deposits into a bank account", "Depósitos en una cuenta bancaria",
        "Пополнение банковского счёта", "向银行账户存款", "銀行口座への入金"),
    "Loja virtual": ("Online store", "Tienda virtual", "Интернет-магазин", "网店", "オンラインストア"),
    "Layout de loja, primeiro projeto": ("Store layout, first project", "Diseño de tienda, primer proyecto",
        "Макет магазина, первый проект", "商店布局，第一个项目", "ストアのレイアウト、最初のプロジェクト"),
    "Página responsiva": ("Responsive page", "Página responsiva", "Адаптивная страница", "响应式页面", "レスポンシブなページ"),
    "Layout que se adapta à tela": ("A layout that adapts to the screen", "Diseño que se adapta a la pantalla",
        "Вёрстка под любой экран", "随屏幕自适应的布局", "画面に合わせて変わるレイアウト"),
    "Introdução ao SASS": ("Intro to SASS", "Introducción a SASS", "Введение в SASS", "SASS 入门", "SASS 入門"),
    "Estilos com variáveis e aninhamento": ("Styles with variables and nesting", "Estilos con variables y anidación",
        "Стили с переменными и вложенностью", "使用变量与嵌套的样式", "変数とネストを使ったスタイル"),
    "Site institucional do curso": ("Course company website", "Sitio institucional del curso",
        "Корпоративный сайт по курсу", "课程中的企业官网", "講座で作ったコーポレートサイト"),
    "celular": ("phone", "celular", "телефон", "手机", "スマホ"),
    "vps": ("vps", "vps", "vps", "vps", "vps"),
    "dns": ("dns", "dns", "dns", "dns", "dns"),
    "nuvem": ("cloud", "nube", "облако", "云", "クラウド"),
    "Infraestrutura própria": ("My own infrastructure", "Infraestructura propia", "Собственная инфраструктура", "自建基础设施", "自前のインフラ"),
    "Onde meus projetos rodam, montado por mim.": ("Where my projects run, set up by me.", "Donde corren mis proyectos, montado por mí.",
        "Где работают мои проекты — всё настроено мной.", "我的项目运行在哪里，全部由我搭建。", "プロジェクトが動く場所を、自分で組みました。"),
    "Servidor Ubuntu na Hostinger com Coolify. Cada push no GitHub vira um deploy em Docker, com HTTPS automático. É onde roda a API Java da Minha bancada.": (
        "An Ubuntu server at Hostinger running Coolify. Every push to GitHub becomes a Docker deploy with automatic HTTPS. It runs the Java API behind Minha bancada.",
        "Servidor Ubuntu en Hostinger con Coolify. Cada push a GitHub se convierte en un deploy con Docker y HTTPS automático. Ahí corre la API Java de Minha bancada.",
        "Сервер Ubuntu в Hostinger с Coolify. Каждый push в GitHub превращается в деплой в Docker с автоматическим HTTPS. Здесь работает Java API для Minha bancada.",
        "Hostinger 上运行 Coolify 的 Ubuntu 服务器。每次推送到 GitHub 都会自动以 Docker 部署，并自动配置 HTTPS。Minha bancada 的 Java API 就运行在这里。",
        "Hostinger 上の Ubuntu サーバーで Coolify を運用。GitHub への push ごとに Docker でデプロイされ、HTTPS も自動です。Minha bancada の Java API が動いています。"),
    "Celular servidor": ("Phone server", "Celular servidor", "Телефон-сервер", "手机服务器", "スマホサーバー"),
    "Transformei um celular antigo num servidor que fica ligado em casa.": (
        "I turned an old phone into a server that stays on at home.", "Convertí un celular viejo en un servidor que queda encendido en casa.",
        "Превратил старый телефон в сервер, который постоянно работает дома.", "我把一部旧手机改造成了在家里常开的服务器。", "古いスマホを、家で常時動くサーバーにしました。"),
    "Rede e domínios": ("Network and domains", "Red y dominios", "Сеть и домены", "网络与域名", "ネットワークとドメイン"),
    "Registrei o ponto.club e ligo cada subdomínio pelo DNS. Configuro CORS, variáveis de ambiente e acesso do GitHub só aos repositórios que cada serviço precisa.": (
        "I registered ponto.club and point each subdomain through DNS. I set up CORS, environment variables and GitHub access limited to the repositories each service needs.",
        "Registré ponto.club y conecto cada subdominio por DNS. Configuro CORS, variables de entorno y acceso de GitHub solo a los repositorios que cada servicio necesita.",
        "Зарегистрировал ponto.club и подключаю каждый поддомен через DNS. Настраиваю CORS, переменные окружения и доступ GitHub только к нужным сервису репозиториям.",
        "我注册了 ponto.club，并通过 DNS 连接每个子域名。我配置 CORS、环境变量，并让 GitHub 只访问每个服务需要的仓库。",
        "ponto.club を登録し、サブドメインを DNS でつないでいます。CORS、環境変数、各サービスに必要なリポジトリだけへの GitHub アクセスも設定しています。"),
    "Nuvem": ("Cloud", "Nube", "Облако", "云服务", "クラウド"),
    "Cloudflare para domínios, Workers e R2. Fly.io no worker de áudio do Dialetto. Supabase, Neon, Render e Resend.": (
        "Cloudflare for domains, Workers and R2. Fly.io for Dialetto's audio worker. Supabase, Neon, Render and Resend.",
        "Cloudflare para dominios, Workers y R2. Fly.io en el worker de audio de Dialetto. Supabase, Neon, Render y Resend.",
        "Cloudflare для доменов, Workers и R2. Fly.io для аудиоворкера Dialetto. Supabase, Neon, Render и Resend.",
        "Cloudflare 用于域名、Workers 和 R2。Fly.io 运行 Dialetto 的音频 worker。另有 Supabase、Neon、Render 和 Resend。",
        "ドメイン、Workers、R2 に Cloudflare。Dialetto の音声 worker に Fly.io。ほかに Supabase、Neon、Render、Resend。"),
    "IA": ("AI", "IA", "ИИ", "AI", "AI"),
    "Programo com agentes de IA: planejo com eles, reviso o que fazem e acompanho os testes no CI. O Agent Kit organiza esse processo.": (
        "I code with AI agents: I plan with them, review what they do and follow the tests in CI. Agent Kit organizes that process.",
        "Programo con agentes de IA: planifico con ellos, reviso lo que hacen y sigo las pruebas en el CI. Agent Kit organiza ese proceso.",
        "Пишу код с ИИ-агентами: планирую с ними, проверяю их работу и слежу за тестами в CI. Agent Kit упорядочивает этот процесс.",
        "我和 AI 智能体一起编程：一起规划，审查它们的产出，并在 CI 中跟进测试。Agent Kit 用来组织这个流程。",
        "AI エージェントと一緒に開発しています。計画を立て、成果をレビューし、CI のテストを確認します。その流れを整理するのが Agent Kit です。"),
    # Reformulação com menu (dez. 2026).
    "Seções": ("Sections", "Secciones", "Разделы", "栏目", "セクション"),
    "Projetos": ("Projects", "Proyectos", "Проекты", "项目", "プロジェクト"),
    "Sobre": ("About", "Sobre mí", "Обо мне", "关于", "プロフィール"),
    "Início": ("Home", "Inicio", "Главная", "首页", "ホーム"),
    "Ver projetos": ("See projects", "Ver proyectos", "Смотреть проекты", "查看项目", "プロジェクトを見る"),
    "Construo apps web e mobile, da interface aos dados.": (
        "I build web and mobile apps, from the interface to the data.",
        "Construyo apps web y mobile, de la interfaz a los datos.",
        "Делаю веб- и мобильные приложения — от интерфейса до данных.",
        "我开发 Web 和移动应用，从界面到数据。",
        "Web とモバイルのアプリを、インターフェースからデータまで作っています。"),
    "Ubuntu com Coolify. Deploy em Docker a cada push.": (
        "Ubuntu with Coolify. A Docker deploy on every push.", "Ubuntu con Coolify. Deploy con Docker en cada push.",
        "Ubuntu с Coolify. Деплой в Docker при каждом push.", "Ubuntu + Coolify，每次推送都用 Docker 部署。", "Ubuntu と Coolify。push ごとに Docker でデプロイ。"),
    "Um celular antigo que virou servidor em casa.": (
        "An old phone turned into a server at home.", "Un celular viejo convertido en servidor en casa.",
        "Старый телефон, ставший домашним сервером.", "一部旧手机改成的家用服务器。", "古いスマホを家のサーバーにしました。"),
    "Domínios": ("Domains", "Dominios", "Домены", "域名", "ドメイン"),
    "Registrei o ponto.club e ligo os subdomínios pelo DNS.": (
        "I registered ponto.club and point the subdomains through DNS.", "Registré ponto.club y conecto los subdominios por DNS.",
        "Зарегистрировал ponto.club и подключаю поддомены через DNS.", "我注册了 ponto.club，并通过 DNS 连接子域名。", "ponto.club を登録し、サブドメインを DNS でつないでいます。"),
    "Cloudflare, Fly.io, Supabase, Neon e Resend.": (
        "Cloudflare, Fly.io, Supabase, Neon and Resend.", "Cloudflare, Fly.io, Supabase, Neon y Resend.",
        "Cloudflare, Fly.io, Supabase, Neon и Resend.", "Cloudflare、Fly.io、Supabase、Neon 和 Resend。", "Cloudflare、Fly.io、Supabase、Neon、Resend。"),
    "Planejo e reviso com agentes. O CI confere.": (
        "I plan and review with agents. CI checks the result.", "Planifico y reviso con agentes. El CI lo comprueba.",
        "Планирую и проверяю с агентами. CI подтверждает.", "我和智能体一起规划和审查，CI 负责检验。", "エージェントと計画・レビューし、CI で確認します。"),
    "Vamos conversar sobre uma vaga.": (
        "Let's talk about a role.", "Hablemos de una vacante.", "Давайте обсудим вакансию.", "聊聊工作机会吧。", "求人についてお話ししましょう。"),
    # Layout com bio e cards (dez. 2026).
    "Tema": ("Theme", "Tema", "Тема", "主题", "テーマ"),
    "Tema claro": ("Light theme", "Tema claro", "Светлая тема", "浅色主题", "ライトテーマ"),
    "Tema escuro": ("Dark theme", "Tema oscuro", "Тёмная тема", "深色主题", "ダークテーマ"),
    "Oi, eu sou Lucas Souza": ("Hi, I'm Lucas Souza", "Hola, soy Lucas Souza", "Привет, я Лукас Соуза", "你好，我是 Lucas Souza", "こんにちは、Lucas Souza です"),
    "desenvolvedor júnior no Rio de Janeiro, focado em mobile e full stack": (
        "a junior developer in Rio de Janeiro, focused on mobile and full stack",
        "desarrollador junior en Río de Janeiro, enfocado en mobile y full stack",
        "junior-разработчик из Рио-де-Жанейро, мобильная и full-stack-разработка",
        "里约热内卢的初级开发者，专注移动端与全栈",
        "リオデジャネイロのジュニア開発者。モバイルとフルスタックが中心です"),
    "Construo apps do começo ao fim. Hoje cuido do": (
        "I build apps from start to finish. Right now I work on", "Construyo apps de principio a fin. Hoy me ocupo de",
        "Делаю приложения от начала до конца. Сейчас занимаюсь", "我从头到尾开发应用。目前我负责", "アプリを最初から最後まで作っています。今取り組んでいるのは"),
    ", onde músicos versionam seus projetos, e do": (
        ", where musicians version their projects, and", ", donde los músicos versionan sus proyectos, y de",
        ", где музыканты ведут версии своих проектов, и", "（音乐人在这里管理项目版本）和", "（ミュージシャンがプロジェクトをバージョン管理する場所）と"),
    ", um diário local-first para iPhone. Também mantenho minha própria": (
        ", a local-first journal for iPhone. I also run my own", ", un diario local-first para iPhone. También mantengo mi propia",
        " — local-first-дневником для iPhone. Ещё поддерживаю собственную", "（一款 local-first 的 iPhone 日记）。我也维护自己的",
        "（iPhone 向けのローカルファーストな日記）。自前の"),
    "infraestrutura": ("infrastructure", "infraestructura", "инфраструктуру", "基础设施", "インフラ"),
    ", de uma VPS a um celular antigo que virou servidor.": (
        ", from a VPS to an old phone turned server.", ", de un VPS a un celular viejo convertido en servidor.",
        ": от VPS до старого телефона, ставшего сервером.", "，从 VPS 到一部改成服务器的旧手机。", "も運用しています。VPS から、サーバーにした古いスマホまで。"),
    "Antes do código, trabalhei com comunicação visual, então penso no produto inteiro, não só na tela. Estudo Full Stack Java na": (
        "Before code, I worked in visual communication, so I think about the whole product, not just the screen. I study Full Stack Java at",
        "Antes del código trabajé en comunicación visual, así que pienso en el producto entero, no solo en la pantalla. Estudio Full Stack Java en",
        "До программирования я работал в визуальных коммуникациях, поэтому думаю о продукте целиком, а не только об экране. Изучаю Full Stack Java в",
        "写代码之前我做过视觉传达，所以我会考虑整个产品，而不只是界面。我正在学习 Full Stack Java，就读于",
        "コードの前はビジュアルコミュニケーションの仕事をしていたので、画面だけでなくプロダクト全体を考えます。Full Stack Java を学んでいる学校は"),
    "e procuro minha primeira vaga.": (
        "and I'm looking for my first role.", "y busco mi primer empleo.", "и ищу первую работу.", "，正在寻找第一份工作。", "で、最初の仕事を探しています。"),
    "Destaques": ("Highlights", "Destacados", "Главное", "精选", "ハイライト"),
    "Mostrar o próximo projeto": ("Show the next project", "Mostrar el siguiente proyecto", "Показать следующий проект", "显示下一个项目", "次のプロジェクトを表示"),
    "Ver todos": ("See all", "Ver todos", "Все проекты", "查看全部", "すべて見る"),
    "Sete projetos do curso, de landing pages a um sistema bancário em JavaScript.": (
        "Seven course projects, from landing pages to a banking system in JavaScript.",
        "Siete proyectos del curso, de landing pages a un sistema bancario en JavaScript.",
        "Семь учебных проектов: от лендингов до банковской системы на JavaScript.",
        "七个课程项目，从落地页到 JavaScript 银行系统。",
        "講座の7つのプロジェクト。ランディングページから JavaScript の銀行システムまで。"),
    "Em andamento · conclusão em 02.2027": (
        "In progress · finishing 02.2027", "En curso · termina en 02.2027", "В процессе · окончание 02.2027", "进行中 · 2027.02 结业", "受講中 · 2027.02 修了予定"),
    "Mais sobre mim": ("More about me", "Más sobre mí", "Обо мне подробнее", "更多关于我", "もっと詳しく"),
    "Infraestrutura": ("Infrastructure", "Infraestructura", "Инфраструктура", "基础设施", "インフラ"),
    "VPS com Coolify": ("VPS with Coolify", "VPS con Coolify", "VPS с Coolify", "VPS + Coolify", "Coolify の VPS"),
    "Domínios e DNS": ("Domains and DNS", "Dominios y DNS", "Домены и DNS", "域名与 DNS", "ドメインと DNS"),
    "Nuvem e IA": ("Cloud and AI", "Nube e IA", "Облако и ИИ", "云与 AI", "クラウドと AI"),
    "Ferramentas": ("Tools", "Herramientas", "Инструменты", "工具", "ツール"),
    "Fechar": ("Close", "Cerrar", "Закрыть", "关闭", "閉じる"),
    "Web · Mobile": ("Web · Mobile", "Web · Mobile", "Веб · мобильные", "Web · 移动端", "Web · モバイル"),
    "IA · CI": ("AI · CI", "IA · CI", "ИИ · CI", "AI · CI", "AI · CI"),
}

# Páginas novas (16 dez. 2026)
T['Lucas Souza, dev júnior no Rio de Janeiro. Apps mobile e full stack, um diário de atualizações e os projetos Dialetto, Monologue, Sonata e Octa.'] = ('Lucas Souza, junior developer in Rio de Janeiro. Mobile and full-stack apps, a dev log and the projects Dialetto, Monologue, Sonata and Octa.', 'Lucas Souza, desarrollador junior en Río de Janeiro. Apps mobile y full stack, un diario de novedades y los proyectos Dialetto, Monologue, Sonata y Octa.', 'Лукас Соуза, junior-разработчик из Рио-де-Жанейро. Мобильные и full-stack-приложения, дневник обновлений и проекты Dialetto, Monologue, Sonata и Octa.', 'Lucas Souza，里约热内卢的初级开发者。移动端与全栈应用、更新日志，以及 Dialetto、Monologue、Sonata 和 Octa 等项目。', 'Lucas Souza。リオデジャネイロのジュニア開発者。モバイルとフルスタックのアプリ、開発日誌、Dialetto・Monologue・Sonata・Octa などのプロジェクト。')
T['Principal'] = ('Main', 'Principal', 'Основное', '主导航', 'メイン')
T['sobre'] = ('about', 'sobre mí', 'обо мне', '关于', 'について')
T['projetos'] = ('projects', 'proyectos', 'проекты', '项目', 'プロジェクト')
T['diário'] = ('log', 'diario', 'дневник', '日志', '日誌')
T['contato'] = ('contact', 'contacto', 'контакты', '联系', '連絡')
T['Páginas'] = ('Pages', 'Páginas', 'Страницы', '页面', 'ページ')
T['Lucas Souza, dev júnior. Construo apps do começo ao fim, com foco em mobile.'] = ('Lucas Souza, junior developer. I build apps end to end, with a focus on mobile.', 'Lucas Souza, desarrollador junior. Construyo apps de principio a fin, con enfoque en mobile.', 'Лукас Соуза, junior-разработчик. Делаю приложения от начала до конца, с упором на мобильные.', 'Lucas Souza，初级开发者。从头到尾打造应用，专注移动端。', 'Lucas Souza、ジュニア開発者。アプリを最初から最後まで作ります。モバイルが中心です。')
T['mexer com o celular'] = ('move with your phone', 'mover con el celular', 'двигать телефоном', '用手机控制', 'スマホを傾けて動かす')
T['no diário'] = ('in the log', 'en el diario', 'в дневнике', '日志', '日誌')
T['todos os direitos reservados · ponto.club ©'] = ('all rights reserved · ponto.club ©', 'todos los derechos reservados · ponto.club ©', 'все права защищены · ponto.club ©', '保留所有权利 · ponto.club ©', '無断転載禁止 · ponto.club ©')
T['minha hora'] = ('my time', 'mi hora', 'у меня', '我的时间', '私の時間')
T['sua hora'] = ('your time', 'tu hora', 'у вас', '你的时间', 'あなたの時間')
T['Redes'] = ('Social', 'Redes', 'Соцсети', '社交', 'SNS')
T['Fale com Lucas Souza por e-mail, LinkedIn ou GitHub.'] = ('Reach Lucas Souza by email, LinkedIn or GitHub.', 'Habla con Lucas Souza por correo, LinkedIn o GitHub.', 'Напишите Лукасу Соузе по почте, в LinkedIn или GitHub.', '通过邮件、LinkedIn 或 GitHub 联系 Lucas Souza。', 'メール、LinkedIn、GitHub で Lucas Souza に連絡できます。')
T['Contato · Lucas Souza'] = ('Contact · Lucas Souza', 'Contacto · Lucas Souza', 'Контакты · Лукас Соуза', '联系 · Lucas Souza', '連絡 · Lucas Souza')
T['Vamos'] = ("Let's", 'Hablemos', 'Давайте', '一起', 'お話し')
T['conversar.'] = ('talk.', 'un rato.', 'поговорим.', '聊聊吧。', 'しましょう。')
T['Procuro minha primeira vaga como dev júnior, em mobile ou full stack. Respondo rápido por e-mail ou pelo LinkedIn.'] = ("I'm looking for my first junior developer role, in mobile or full stack. I reply quickly by email or on LinkedIn.", 'Busco mi primer empleo como desarrollador junior, en mobile o full stack. Respondo rápido por correo o LinkedIn.', 'Ищу первую работу junior-разработчиком: мобильная или full-stack-разработка. Быстро отвечаю по почте и в LinkedIn.', '我在寻找第一份初级开发工作，移动端或全栈方向。邮件或 LinkedIn 都会很快回复。', 'モバイルかフルスタックのジュニア開発者として、最初の仕事を探しています。メールか LinkedIn ですぐ返信します。')
T['e-mail'] = ('email', 'correo', 'почта', '邮件', 'メール')
T['O diário de Lucas Souza: atualizações curtas sobre projetos, estudos e a vida de dev.'] = ("Lucas Souza's log: short updates on projects, studies and life as a developer.", 'El diario de Lucas Souza: novedades cortas sobre proyectos, estudios y la vida de dev.', 'Дневник Лукаса Соузы: короткие заметки о проектах, учёбе и жизни разработчика.', 'Lucas Souza 的日志：关于项目、学习和开发生活的简短更新。', 'Lucas Souza の日誌。プロジェクト、勉強、開発者としての日々の短い記録。')
T['Diário · Lucas Souza'] = ('Log · Lucas Souza', 'Diario · Lucas Souza', 'Дневник · Лукас Соуза', '日志 · Lucas Souza', '日誌 · Lucas Souza')
T['diário.'] = ('log.', 'diario.', 'дневник.', '日志。', '日誌。')
T['Um changelog da minha vida de dev: o que fiz, o que aprendi e o que mudou nos projetos.'] = ('A changelog of my life as a developer: what I did, what I learned and what changed in my projects.', 'Un changelog de mi vida de dev: lo que hice, lo que aprendí y lo que cambió en los proyectos.', 'Журнал изменений моей жизни разработчика: что сделал, чему научился и что поменялось в проектах.', '我开发生活的更新记录：做了什么、学到什么、项目有哪些变化。', '開発者としての変更履歴。やったこと、学んだこと、プロジェクトで変わったこと。')
T['Projetos de Lucas Souza: Dialetto, Monologue, Sonata, Octa, Cmovee, Minha bancada e Agent Kit.'] = ('Projects by Lucas Souza: Dialetto, Monologue, Sonata, Octa, Cmovee, Minha bancada and Agent Kit.', 'Proyectos de Lucas Souza: Dialetto, Monologue, Sonata, Octa, Cmovee, Minha bancada y Agent Kit.', 'Проекты Лукаса Соузы: Dialetto, Monologue, Sonata, Octa, Cmovee, Minha bancada и Agent Kit.', 'Lucas Souza 的项目：Dialetto、Monologue、Sonata、Octa、Cmovee、Minha bancada 和 Agent Kit。', 'Lucas Souza のプロジェクト：Dialetto、Monologue、Sonata、Octa、Cmovee、Minha bancada、Agent Kit。')
T['Projetos · Lucas Souza'] = ('Projects · Lucas Souza', 'Proyectos · Lucas Souza', 'Проекты · Лукас Соуза', '项目 · Lucas Souza', 'プロジェクト · Lucas Souza')
T['projetos.'] = ('projects.', 'proyectos.', 'проекты.', '项目。', 'プロジェクト。')
T['07 projetos · 03 estudos de caso'] = ('07 projects · 03 case studies', '07 proyectos · 03 casos de estudio', '07 проектов · 03 разбора', '07 个项目 · 03 个案例', '07 プロジェクト · 03 ケーススタディ')
T['Página inicial do Dialetto em pontos azuis'] = ('Dialetto home page drawn in blue dots', 'Página de inicio de Dialetto en puntos azules', 'Главная Dialetto из синих точек', '用蓝点绘制的 Dialetto 首页', '青いドットで描いた Dialetto のトップページ')
T['Arte do Monologue em pontos rosa'] = ('Monologue artwork in pink dots', 'Arte de Monologue en puntos rosas', 'Иллюстрация Monologue из розовых точек', '用粉点绘制的 Monologue 插画', 'ピンクのドットで描いた Monologue のアート')
T['Tela do Sonata em pontos azuis'] = ('Sonata screen in blue dots', 'Pantalla de Sonata en puntos azules', 'Экран Sonata из синих точек', '用蓝点绘制的 Sonata 界面', '青いドットで描いた Sonata の画面')
T['Tela do Octa em pontos rosa'] = ('Octa screen in pink dots', 'Pantalla de Octa en puntos rosas', 'Экран Octa из розовых точек', '用粉点绘制的 Octa 界面', 'ピンクのドットで描いた Octa の画面')
T['Mapa do Cmovee em pontos vermelhos'] = ('Cmovee map in red dots', 'Mapa de Cmovee en puntos rojos', 'Карта Cmovee из красных точек', '用红点绘制的 Cmovee 地图', '赤いドットで描いた Cmovee の地図')
T['Bancada de cartas em pontos pretos'] = ('Card bench in black dots', 'Mesa de cartas en puntos negros', 'Стол с карточками из чёрных точек', '用黑点绘制的卡牌工作台', '黒いドットで描いたカードの作業台')
T['Arte do Agent Kit em pontos vermelhos'] = ('Agent Kit artwork in red dots', 'Arte de Agent Kit en puntos rojos', 'Иллюстрация Agent Kit из красных точек', '用红点绘制的 Agent Kit 插画', '赤いドットで描いた Agent Kit のアート')
T['Quem é Lucas Souza: dev júnior no Rio de Janeiro, estudos na EBAC, infraestrutura própria e jeito de trabalhar.'] = ('Who Lucas Souza is: junior developer in Rio de Janeiro, studies at EBAC, his own infrastructure and how he works.', 'Quién es Lucas Souza: desarrollador junior en Río de Janeiro, estudios en EBAC, infraestructura propia y forma de trabajar.', 'Кто такой Лукас Соуза: junior-разработчик из Рио-де-Жанейро, учёба в EBAC, своя инфраструктура и подход к работе.', '关于 Lucas Souza：里约热内卢的初级开发者、EBAC 学习、自建基础设施和工作方式。', 'Lucas Souza について。リオデジャネイロのジュニア開発者、EBAC での勉強、自前のインフラ、仕事の進め方。')
T['Sobre · Lucas Souza'] = ('About · Lucas Souza', 'Sobre mí · Lucas Souza', 'Обо мне · Лукас Соуза', '关于 · Lucas Souza', 'について · Lucas Souza')
T['Oi, eu sou o Lucas.'] = ("Hi, I'm Lucas.", 'Hola, soy Lucas.', 'Привет, я Лукас.', '你好，我是 Lucas。', 'こんにちは、Lucas です。')
T['Construo apps do começo ao fim,'] = ('I build apps end to end,', 'Construyo apps de principio a fin,', 'Делаю приложения от начала до конца,', '我从头到尾打造应用，', 'アプリを最初から最後まで作ります。')
T['com foco em mobile.'] = ('with a focus on mobile.', 'con enfoque en mobile.', 'с упором на мобильные.', '专注移动端。', 'モバイルが中心です。')
T['Mobile primeiro'] = ('Mobile first', 'Mobile primero', 'Сначала мобильные', '移动优先', 'モバイル優先')
T['Apps que cabem no bolso: iPhone, Android e o que vier.'] = ('Apps that fit in your pocket: iPhone, Android and whatever comes next.', 'Apps que caben en el bolsillo: iPhone, Android y lo que venga.', 'Приложения в кармане: iPhone, Android и всё, что появится дальше.', '装进口袋的应用：iPhone、Android，以及未来的设备。', 'ポケットに入るアプリ。iPhone、Android、そしてこれからのデバイス。')
T['Do começo ao fim'] = ('End to end', 'De principio a fin', 'От начала до конца', '从头到尾', '最初から最後まで')
T['Interface, API, banco e deploy no mesmo projeto.'] = ('Interface, API, database and deploy in the same project.', 'Interfaz, API, base de datos y deploy en el mismo proyecto.', 'Интерфейс, API, база данных и деплой в одном проекте.', '界面、API、数据库和部署，都在同一个项目里。', '画面、API、データベース、デプロイまでひとつのプロジェクトで。')
T['Infra própria'] = ('My own infrastructure', 'Infra propia', 'Своя инфраструктура', '自建基础设施', '自前のインフラ')
T['VPS com Coolify, domínios e um celular antigo que virou servidor.'] = ('A VPS with Coolify, domains and an old phone turned into a server.', 'VPS con Coolify, dominios y un celular viejo convertido en servidor.', 'VPS с Coolify, домены и старый телефон, ставший сервером.', 'Coolify 上的 VPS、域名，还有一部改成服务器的旧手机。', 'Coolify の VPS、ドメイン、サーバーにした古いスマホ。')
T['IA dirigida'] = ('AI, directed', 'IA dirigida', 'ИИ под контролем', '由我主导的 AI', 'AI は私が指揮')
T['Programo com agentes de IA: eu decido, reviso e testo.'] = ('I code with AI agents: I decide, review and test.', 'Programo con agentes de IA: yo decido, reviso y pruebo.', 'Пишу код с ИИ-агентами: решаю, проверяю и тестирую сам.', '我和 AI 代理一起编程：由我决定、审查和测试。', 'AI エージェントと開発します。決めるのも、レビューも、テストも私です。')
T['Full Stack Java na EBAC, com conclusão prevista em fevereiro de 2027. Os projetos do curso estão no meu GitHub.'] = ('Full Stack Java at EBAC, expected to finish in February 2027. The course projects are on my GitHub.', 'Full Stack Java en EBAC, con fin previsto en febrero de 2027. Los proyectos del curso están en mi GitHub.', 'Full Stack Java в EBAC, окончание в феврале 2027 года. Проекты курса — в моём GitHub.', '在 EBAC 学习 Full Stack Java，预计 2027 年 2 月结业。课程项目在我的 GitHub 上。', 'EBAC で Full Stack Java を受講中、2027 年 2 月修了予定。課題は GitHub にあります。')
T['Java, Spring Boot e PostgreSQL na API da Minha bancada. Supabase no Dialetto e uma API em Go no Octa.'] = ('Java, Spring Boot and PostgreSQL in the Minha bancada API. Supabase in Dialetto and a Go API in Octa.', 'Java, Spring Boot y PostgreSQL en la API de Minha bancada. Supabase en Dialetto y una API en Go en Octa.', 'Java, Spring Boot и PostgreSQL в API Minha bancada. Supabase в Dialetto и API на Go в Octa.', 'Minha bancada 的 API 用 Java、Spring Boot 和 PostgreSQL；Dialetto 用 Supabase；Octa 有一个 Go API。', 'Minha bancada の API は Java・Spring Boot・PostgreSQL。Dialetto は Supabase、Octa は Go の API。')
T['Git, GitHub Actions e testes com Maestro, Cypress e React Testing Library. Agentes de IA fazem parte da implementação e da revisão.'] = ('Git, GitHub Actions and tests with Maestro, Cypress and React Testing Library. AI agents are part of implementation and review.', 'Git, GitHub Actions y pruebas con Maestro, Cypress y React Testing Library. Los agentes de IA son parte de la implementación y la revisión.', 'Git, GitHub Actions и тесты на Maestro, Cypress и React Testing Library. ИИ-агенты участвуют в разработке и ревью.', 'Git、GitHub Actions，以及 Maestro、Cypress 和 React Testing Library 测试。AI 代理参与实现和审查。', 'Git、GitHub Actions、Maestro・Cypress・React Testing Library のテスト。AI エージェントは実装とレビューに参加します。')
T['Antes do código'] = ('Before code', 'Antes del código', 'До кода', '写代码之前', 'コードの前は')
T['Trabalhei com comunicação visual, então penso no produto inteiro, não só na tela.'] = ('I worked in visual communication, so I think about the whole product, not just the screen.', 'Trabajé en comunicación visual, así que pienso en el producto entero, no solo en la pantalla.', 'Я работал в визуальных коммуникациях, поэтому думаю о продукте целиком, а не только об экране.', '我做过视觉传达，所以会考虑整个产品，而不只是界面。', 'ビジュアルコミュニケーションの仕事をしていたので、画面だけでなくプロダクト全体を考えます。')
T['Procuro minha primeira vaga'] = ("I'm looking for my first role", 'Busco mi primer empleo', 'Ищу первую работу', '我在寻找第一份工作', '最初の仕事を探しています')
T['como dev júnior.'] = ('as a junior developer.', 'como desarrollador junior.', 'junior-разработчиком.', '初级开发者。', 'ジュニア開発者として。')
T['Vamos conversar'] = ("Let's talk", 'Hablemos', 'Давайте поговорим', '聊聊吧', '話しましょう')
T['Ver projetos'] = ('See projects', 'Ver proyectos', 'Смотреть проекты', '查看项目', 'プロジェクトを見る')
T['Estudos'] = ('Studies', 'Estudios', 'Учёба', '学习', '勉強')
T['Infraestrutura'] = ('Infrastructure', 'Infraestructura', 'Инфраструктура', '基础设施', 'インフラ')
T['Como trabalho'] = ('How I work', 'Cómo trabajo', 'Как я работаю', '我的工作方式', '仕事の進め方')
T['Retrato ilustrado de Lucas Souza'] = ('Illustrated portrait of Lucas Souza', 'Retrato ilustrado de Lucas Souza', 'Иллюстрированный портрет Лукаса Соузы', 'Lucas Souza 的插画肖像', 'Lucas Souza のイラストの肖像')
T['estudo de caso'] = ('case study', 'caso de estudio', 'разбор', '案例', 'ケーススタディ')
T['app no ar'] = ('live app', 'app en línea', 'работает', '已上线', '公開中')
T['atualizações'] = ('updates', 'novedades', 'обновлений', '条更新', '件の更新')

DYNAMIC_AND_KEPT = {"language", "gesture", "canvas", "height", "count_one", "count_other", "profile_age"}


def main():
    root = pathlib.Path(__file__).resolve().parents[1] / "src" / "dist"
    import importlib.util
    spec = importlib.util.spec_from_file_location("keys", pathlib.Path(__file__).with_name("chaves.py"))
    keys_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(keys_mod)
    used = keys_mod.collect(root)
    for i, lang in enumerate(LANGS):
        path = root / "locales" / f"{lang}.json"
        old = json.loads(path.read_text())
        out = {}
        for key in used:
            if key in T:
                out[key] = T[key][i]
            elif key in old:
                out[key] = old[key]
        for key in DYNAMIC_AND_KEPT:
            if key in old:
                out[key] = old[key]
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
        missing = [k for k in used if k not in out]
        print(lang, len(out), "entradas; sem tradução (nomes próprios e posts do diário):", len(missing))


if __name__ == "__main__":
    main()
