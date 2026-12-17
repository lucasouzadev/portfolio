"""Traduções da página inicial e das páginas de projeto (dez. 2026).

Cada entrada: texto em português -> (en, es, ru, zh-Hans, ja).
Rode `python3 tools/traducoes.py` na raiz do repositório para regravar src/dist/locales/*.json.
As chaves antigas que o site não usa mais são removidas; as que continuam iguais mantêm a tradução antiga.
"""
import json
import pathlib

LANGS = ["en", "es", "ru", "zh-Hans", "ja"]
T = {
    "Tipo": ("Type", "Tipo", "Тип", "类型", "種類"),
    "Ilustração de Lucas Souza": ("Illustration of Lucas Souza", "Ilustración de Lucas Souza", "Иллюстрация: Лукас Соуза", "Lucas Souza 的插画", "Lucas Souza のイラスト"),
    "Ilustração de uma esfera rosa, usada nos estudos": ("Illustration of a pink sphere, used for the studies", "Ilustración de una esfera rosa, usada en los estudios", "Иллюстрация розовой сферы для раздела учёбы", "用于学习部分的粉色球体插画", "学習セクションで使うピンクの球体のイラスト"),
    "Projetos compartilhados no Dialetto, com capas e botões de tocar": ("Shared projects in Dialetto, with covers and play buttons", "Proyectos compartidos en Dialetto, con portadas y botones de reproducir", "Общие проекты в Dialetto с обложками и кнопками воспроизведения", "Dialetto 中的共享项目，带封面和播放按钮", "カバーと再生ボタンが並ぶ Dialetto の共有プロジェクト"),
    "Página inicial do Dialetto no celular": ("Dialetto home page on a phone", "Página de inicio de Dialetto en el móvil", "Главная страница Dialetto на телефоне", "手机上的 Dialetto 首页", "スマートフォンで見た Dialetto のトップページ"),
    "Sequência de quadros do Monologue no iPhone, com notas em forma de conversa": ("Sequence of Monologue frames on iPhone, with notes shaped like a conversation", "Secuencia de cuadros de Monologue en el iPhone, con notas en forma de conversación", "Последовательность кадров Monologue на iPhone с заметками в виде переписки", "iPhone 上 Monologue 的一组画面，笔记以对话形式呈现", "会話のようなメモが並ぶ iPhone 版 Monologue の連続フレーム"),
    "Boas-vindas do Cmovee no computador, com a bússola ao fundo": ("Cmovee welcome screen on a computer, with the compass behind it", "Bienvenida de Cmovee en el ordenador, con la brújula al fondo", "Приветствие Cmovee на компьютере, на фоне компаса", "电脑上的 Cmovee 欢迎页，背景是指南针", "パソコンで見た Cmovee のようこそ画面と背景のコンパス"),
    "Primeira tela de boas-vindas do Cmovee no celular": ("First Cmovee welcome screen on a phone", "Primera pantalla de bienvenida de Cmovee en el móvil", "Первый экран приветствия Cmovee на телефоне", "手机上 Cmovee 的第一个欢迎页", "スマートフォンで見た Cmovee の最初のようこそ画面"),
    "Tela de lugares e missões do Cmovee no celular": ("Cmovee places and missions screen on a phone", "Pantalla de lugares y misiones de Cmovee en el móvil", "Экран мест и миссий Cmovee на телефоне", "手机上 Cmovee 的地点与任务页", "スマートフォンで見た Cmovee の場所とミッションの画面"),
    "Biblioteca de gravações do Sonata no celular": ("Sonata recordings library on a phone", "Biblioteca de grabaciones de Sonata en el móvil", "Библиотека записей Sonata на телефоне", "手机上 Sonata 的录音库", "スマートフォンで見た Sonata の録音ライブラリ"),
    "Biblioteca vazia do Octa no celular, com o botão para colar um link": ("Empty Octa library on a phone, with the button to paste a link", "Biblioteca vacía de Octa en el móvil, con el botón para pegar un enlace", "Пустая библиотека Octa на телефоне с кнопкой для вставки ссылки", "手机上空的 Octa 库，带粘贴链接按钮", "リンクを貼るボタンがある、空の Octa ライブラリ（スマートフォン）"),
    "Exemplo do Octa tocando um vídeo a partir de um link": ("Octa example playing a video from a link", "Ejemplo de Octa reproduciendo un video desde un enlace", "Пример Octa: видео воспроизводится по ссылке", "Octa 示例：通过链接播放视频", "リンクから動画を再生する Octa の例"),
    'Tarefas como missões num mapa: uma bússola noturna com o bairro real em 3D aponta para onde cada missão está.': ('Tasks as missions on a map: a night compass with your real neighborhood in 3D points to where each mission is.', 'Tareas como misiones en un mapa: una brújula nocturna con el barrio real en 3D apunta hacia cada misión.', 'Задачи как миссии на карте: ночной компас с настоящим районом в 3D указывает, где каждая миссия.', '把任务变成地图上的任务点：一个带有真实街区 3D 场景的夜间指南针，指向每个任务所在的位置。', 'タスクを地図上のミッションに。実際の街を 3D で映す夜のコンパスが、各ミッションの場所を指します。'),
    'Bússola do Cmovee com o bairro em 3D': ('Cmovee compass with the neighborhood in 3D', 'Brújula de Cmovee con el barrio en 3D', 'Компас Cmovee с районом в 3D', 'Cmovee 指南针与 3D 街区', '街を 3D で表示する Cmovee のコンパス'),
    'Projeto independente · Mobile e web': ('Independent project · Mobile and web', 'Proyecto independiente · Mobile y web', 'Независимый проект · Мобильный и веб', '独立项目 · 移动端与网页', '個人プロジェクト · モバイルとウェブ'),
    'Cada tarefa vira uma missão presa a um lugar. A bússola gira com o celular, mostra o bairro em 3D e aponta o caminho; ao chegar, a missão pode ser concluída e rende XP, nível e sequência de dias.': ('Each task becomes a mission tied to a place. The compass turns with the phone, shows the neighborhood in 3D and points the way; once you arrive, you can complete the mission and earn XP, levels and day streaks.', 'Cada tarea se convierte en una misión ligada a un lugar. La brújula gira con el móvil, muestra el barrio en 3D y señala el camino; al llegar, la misión se completa y da XP, nivel y racha de días.', 'Каждая задача становится миссией, привязанной к месту. Компас поворачивается вместе с телефоном, показывает район в 3D и указывает путь; на месте миссию можно завершить и получить опыт, уровень и серию дней.', '每个任务都绑定一个地点。指南针随手机转动，显示 3D 街区并指引方向；到达后即可完成任务，获得经验、等级和连续天数。', 'タスクはそれぞれ場所に結びついたミッションになります。コンパスはスマホと一緒に回り、街を 3D で表示して道を示します。到着したらミッションを完了し、XP・レベル・連続日数を獲得できます。'),
    'Um só código em Svelte atende a web e, pelo Capacitor, iOS e Android. A cena 3D carrega depois da bússola, então o app responde na hora mesmo sem WebGL. O mapa vem de blocos servidos pelo meu próprio servidor, com cache no aparelho.': ('One Svelte codebase serves the web and, through Capacitor, iOS and Android. The 3D scene loads after the compass, so the app responds right away even without WebGL. The map comes from tiles served by my own server, cached on the device.', 'Un solo código en Svelte sirve a la web y, con Capacitor, a iOS y Android. La escena 3D carga después de la brújula, así que la app responde al instante incluso sin WebGL. El mapa viene de teselas de mi propio servidor, con caché en el dispositivo.', 'Один код на Svelte работает в вебе и через Capacitor на iOS и Android. 3D-сцена загружается после компаса, поэтому приложение отвечает сразу даже без WebGL. Карта строится из тайлов с моего собственного сервера и кэшируется на устройстве.', '同一套 Svelte 代码同时支持网页，并通过 Capacitor 支持 iOS 和 Android。3D 场景在指南针之后加载，即使没有 WebGL 应用也能立即响应。地图来自我自己服务器提供的瓦片，并缓存在设备上。', 'Svelte の同じコードでウェブに対応し、Capacitor で iOS と Android にも対応。3D シーンはコンパスの後に読み込むので、WebGL がなくてもすぐ反応します。地図は自分のサーバーから配信するタイルで、端末にキャッシュします。'),
    'Defino a ideia, a interface e as regras do jogo, e desenvolvo com agentes de IA. Testo no iPhone o sensor de direção, o GPS e o mapa, e registro cada decisão no repositório.': ('I define the idea, the interface and the game rules, and build it with AI agents. I test the heading sensor, GPS and map on the iPhone, and record each decision in the repository.', 'Defino la idea, la interfaz y las reglas del juego, y desarrollo con agentes de IA. Pruebo en el iPhone el sensor de dirección, el GPS y el mapa, y registro cada decisión en el repositorio.', 'Я задаю идею, интерфейс и правила игры и разрабатываю с ИИ-агентами. Проверяю на iPhone датчик направления, GPS и карту и записываю каждое решение в репозитории.', '我负责构想、界面和游戏规则，并与 AI 代理一起开发。我在 iPhone 上测试方向传感器、GPS 和地图，并在仓库中记录每个决定。', 'アイデア、インターフェース、ゲームのルールを決め、AI エージェントと一緒に開発しています。iPhone で方位センサー、GPS、地図をテストし、決めたことはすべてリポジトリに記録します。'),
    'Bússola com o bairro real em 3D, feito de prédios, ruas, água e parques do OpenStreetMap.': ('A compass with the real neighborhood in 3D, built from OpenStreetMap buildings, streets, water and parks.', 'Brújula con el barrio real en 3D, hecho con edificios, calles, agua y parques de OpenStreetMap.', 'Компас с настоящим районом в 3D из зданий, улиц, воды и парков OpenStreetMap.', '带真实 3D 街区的指南针，由 OpenStreetMap 的建筑、街道、水域和公园构成。', 'OpenStreetMap の建物・道路・水辺・公園で作った、実際の街の 3D コンパス。'),
    'Missões com lugar, prazo, prioridade e condições, guardadas no aparelho.': ('Missions with a place, deadline, priority and conditions, stored on the device.', 'Misiones con lugar, plazo, prioridad y condiciones, guardadas en el dispositivo.', 'Миссии с местом, сроком, приоритетом и условиями, хранятся на устройстве.', '带地点、期限、优先级和条件的任务，保存在设备上。', '場所・期限・優先度・条件を持つミッションを端末に保存。'),
    'Mapa expandido com pinos, rastro e linha até o destino.': ('Expanded map with pins, a trail and a line to the destination.', 'Mapa ampliado con pines, rastro y línea hasta el destino.', 'Развёрнутая карта с метками, следом и линией до цели.', '展开地图，带图钉、轨迹和到目的地的连线。', 'ピン、軌跡、目的地までの線が出る拡大マップ。'),
    'XP, nível, sequência de dias e conquistas calculados do histórico.': ('XP, levels, day streaks and achievements calculated from history.', 'XP, nivel, racha de días y logros calculados a partir del historial.', 'Опыт, уровни, серии дней и достижения считаются по истории.', '根据历史计算经验、等级、连续天数和成就。', '履歴から計算する XP・レベル・連続日数・実績。'),
    'Arte dos estudos em pontos': ('Studies artwork in dots', 'Arte de los estudios en puntos', 'Иллюстрация учёбы из точек', '点阵风格的学习插图', 'ドットで描いた学習のアート'),
    'Uma biblioteca de vídeos feita só de links: cole um link do YouTube, Shorts, Reels ou TikTok e ganhe um player.': ('A video library made only of links: paste a YouTube, Shorts, Reels or TikTok link and get a player.', 'Una biblioteca de videos hecha solo de enlaces: pega un enlace de YouTube, Shorts, Reels o TikTok y obtén un reproductor.', 'Видеотека только из ссылок: вставьте ссылку на YouTube, Shorts, Reels или TikTok и получите плеер.', '只由链接组成的视频库：粘贴 YouTube、Shorts、Reels 或 TikTok 链接，就能得到一个播放器。', 'リンクだけでできた動画ライブラリ。YouTube・Shorts・Reels・TikTok のリンクを貼ればプレーヤーになります。'),
    'Tela do Octa com a biblioteca de vídeos': ('Octa screen with the video library', 'Pantalla de Octa con la biblioteca de videos', 'Экран Octa с видеотекой', 'Octa 的视频库界面', '動画ライブラリを表示した Octa の画面'),
    'Projeto independente · Web': ('Independent project · Web', 'Proyecto independiente · Web', 'Независимый проект · Веб', '独立项目 · 网页', '個人プロジェクト · ウェブ'),
    'Não existe upload: o vídeo continua no player de origem, e o Octa organiza os links em coleções para assistir em sequência. A biblioteca fica no aparelho de quem usa, sem conta, e o app avisa quando um vídeo sai do ar.': ("There is no upload: the video stays in its original player, and Octa organizes the links into collections to watch in sequence. The library lives on the user's device, with no account, and the app warns when a video goes offline.", 'No hay subida: el video sigue en su reproductor original y Octa organiza los enlaces en colecciones para ver en secuencia. La biblioteca queda en el dispositivo de quien la usa, sin cuenta, y la app avisa cuando un video deja de estar disponible.', 'Загрузки нет: видео остаётся в исходном плеере, а Octa собирает ссылки в коллекции для просмотра подряд. Библиотека хранится на устройстве, без аккаунта, и приложение сообщает, когда видео пропадает.', '没有上传：视频留在原来的播放器里，Octa 把链接整理成合集按顺序观看。视频库保存在使用者的设备上，无需账号，视频下线时应用会提醒。', 'アップロードはありません。動画は元のプレーヤーに残したまま、Octa がリンクをコレクションにまとめて続けて見られるようにします。ライブラリはアカウントなしで端末に保存され、動画が見られなくなると知らせます。'),
    'O front é um PWA em SvelteKit com TypeScript, publicado na Vercel, com a biblioteca guardada no IndexedDB. Uma API pequena em Go, sem estado, resolve os links e confere se continuam no ar.': ('The front end is a SvelteKit PWA in TypeScript, deployed on Vercel, with the library stored in IndexedDB. A small stateless Go API resolves the links and checks whether they are still online.', 'El front es una PWA en SvelteKit con TypeScript, publicada en Vercel, con la biblioteca guardada en IndexedDB. Una API pequeña en Go, sin estado, resuelve los enlaces y comprueba si siguen disponibles.', 'Фронтенд — PWA на SvelteKit и TypeScript на Vercel, библиотека хранится в IndexedDB. Небольшой API на Go без состояния разбирает ссылки и проверяет, доступны ли они.', '前端是用 SvelteKit 和 TypeScript 写的 PWA，部署在 Vercel，视频库存放在 IndexedDB。一个小巧的无状态 Go API 负责解析链接并检查是否仍可访问。', 'フロントは SvelteKit と TypeScript の PWA で Vercel に公開し、ライブラリは IndexedDB に保存。小さなステートレスの Go API がリンクを解決し、まだ公開されているか確認します。'),
    'Escolhi a stack para aprender Go e algo diferente do que já usava. Desenho a interface e desenvolvo com agentes de IA.': ('I picked the stack to learn Go and something different from what I already used. I design the interface and build it with AI agents.', 'Elegí el stack para aprender Go y algo distinto de lo que ya usaba. Diseño la interfaz y desarrollo con agentes de IA.', 'Я выбрал стек, чтобы изучить Go и что-то новое для себя. Проектирую интерфейс и разрабатываю с ИИ-агентами.', '我选择这套技术栈是为了学习 Go 和不同于以往的东西。我设计界面，并与 AI 代理一起开发。', 'Go と、これまでと違う技術を学ぶためにこの構成を選びました。インターフェースを設計し、AI エージェントと一緒に開発しています。'),
    'Coleções de vídeos a partir de links.': ('Video collections built from links.', 'Colecciones de videos a partir de enlaces.', 'Коллекции видео из ссылок.', '由链接组成的视频合集。', 'リンクから作る動画コレクション。'),
    'YouTube, Shorts, Reels, TikTok e arquivos de vídeo no mesmo player.': ('YouTube, Shorts, Reels, TikTok and video files in the same player.', 'YouTube, Shorts, Reels, TikTok y archivos de video en el mismo reproductor.', 'YouTube, Shorts, Reels, TikTok и видеофайлы в одном плеере.', 'YouTube、Shorts、Reels、TikTok 和视频文件在同一个播放器中。', 'YouTube・Shorts・Reels・TikTok・動画ファイルを同じプレーヤーで。'),
    'Coleções em 3D e aviso quando um link sai do ar.': ('3D collections and an alert when a link goes offline.', 'Colecciones en 3D y aviso cuando un enlace deja de funcionar.', 'Коллекции в 3D и предупреждение, когда ссылка пропадает.', '3D 合集，链接失效时会提醒。', '3D のコレクションと、リンク切れのお知らせ。'),
    'App instalável que guarda tudo no aparelho.': ('An installable app that keeps everything on the device.', 'App instalable que guarda todo en el dispositivo.', 'Устанавливаемое приложение, всё хранится на устройстве.', '可安装的应用，所有内容都保存在设备上。', 'すべてを端末に保存するインストール型アプリ。'),
    'Um afinador que grava: mostra a nota e o quanto ela está fora, guarda o que você tocou e compara cada take com uma gravação de referência.': ('A tuner that records: it shows the note and how far off it is, saves what you played and compares each take with a reference recording.', 'Un afinador que graba: muestra la nota y cuánto está desafinada, guarda lo que tocaste y compara cada toma con una grabación de referencia.', 'Тюнер, который записывает: показывает ноту и отклонение, сохраняет сыгранное и сравнивает каждый дубль с эталонной записью.', '会录音的调音器：显示音符和偏差，保存你的演奏，并把每一次录音与参考录音对比。', '録音できるチューナー。音名とずれを表示し、演奏を保存して、各テイクを参考録音と比べます。'),
    'Tela do afinador do Sonata': ('Sonata tuner screen', 'Pantalla del afinador de Sonata', 'Экран тюнера Sonata', 'Sonata 调音器界面', 'Sonata のチューナー画面'),
    'Afinar e gravar costumam ficar em apps separados. O Sonata junta os dois para estudantes e músicos: o afinador e a gravação são de uso livre, e quem quiser estudar uma melodia vê a evolução numa linha de progresso.': ('Tuning and recording usually live in separate apps. Sonata brings them together for students and musicians: the tuner and recorder are free to use, and anyone studying a melody can see their progress on a timeline.', 'Afinar y grabar suelen estar en apps separadas. Sonata une ambas para estudiantes y músicos: el afinador y la grabación son de uso libre, y quien estudia una melodía ve su evolución en una línea de progreso.', 'Настройка и запись обычно живут в разных приложениях. Sonata объединяет их для учеников и музыкантов: тюнер и запись доступны свободно, а при разучивании мелодии видна линия прогресса.', '调音和录音通常分散在不同的应用里。Sonata 把两者结合起来，服务学生和音乐人：调音器和录音可以自由使用，练习旋律时还能在进度线上看到成长。', 'チューニングと録音はふつう別々のアプリです。Sonata は学生とミュージシャンのためにその二つをまとめました。チューナーと録音は自由に使え、メロディを練習するときは進歩のラインで成長が見られます。'),
    'A interface é web, em Svelte com TypeScript, e vai para iOS e Android pelo Capacitor. A captura de áudio usa um plugin nativo em Swift e Kotlin, com o mesmo detector de nota nas três linguagens, para o afinador responder sem atraso.': ('The interface is web-based, in Svelte with TypeScript, and reaches iOS and Android through Capacitor. Audio capture uses a native plugin in Swift and Kotlin, with the same pitch detector in all three languages, so the tuner responds without delay.', 'La interfaz es web, en Svelte con TypeScript, y llega a iOS y Android con Capacitor. La captura de audio usa un plugin nativo en Swift y Kotlin, con el mismo detector de notas en los tres lenguajes, para que el afinador responda sin retraso.', 'Веб-интерфейс на Svelte и TypeScript работает на iOS и Android через Capacitor. Запись звука идёт через нативный плагин на Swift и Kotlin с одинаковым детектором ноты на трёх языках, чтобы тюнер отвечал без задержки.', '界面是基于网页的 Svelte 和 TypeScript，通过 Capacitor 运行在 iOS 和 Android 上。音频采集使用 Swift 和 Kotlin 的原生插件，三种语言里是同一个音高检测器，让调音器没有延迟。', 'インターフェースは Svelte と TypeScript のウェブで、Capacitor で iOS と Android に。音声の取り込みは Swift と Kotlin のネイティブプラグインで、三つの言語に同じ音程検出を入れ、遅れなく反応します。'),
    'Defino o produto e a interface e desenvolvo com agentes de IA, seguindo o meu Agent Kit. Builds e testes rodam no GitHub Actions.': ('I define the product and the interface and build it with AI agents, following my Agent Kit. Builds and tests run on GitHub Actions.', 'Defino el producto y la interfaz y desarrollo con agentes de IA, siguiendo mi Agent Kit. Los builds y las pruebas corren en GitHub Actions.', 'Я определяю продукт и интерфейс и разрабатываю с ИИ-агентами по своему Agent Kit. Сборки и тесты идут в GitHub Actions.', '我定义产品和界面，并按照自己的 Agent Kit 与 AI 代理一起开发。构建和测试在 GitHub Actions 上运行。', 'プロダクトとインターフェースを決め、自分の Agent Kit に沿って AI エージェントと開発しています。ビルドとテストは GitHub Actions で動きます。'),
    'Afinador em tempo real, com a nota e os cents de diferença.': ('Real-time tuner showing the note and how many cents off it is.', 'Afinador en tiempo real, con la nota y los cents de diferencia.', 'Тюнер в реальном времени: нота и отклонение в центах.', '实时调音器，显示音符和偏差音分。', '音名とセントのずれを表示するリアルタイムチューナー。'),
    'Gravações guardadas no aparelho, sem conta e sem servidor.': ('Recordings saved on the device, with no account and no server.', 'Grabaciones guardadas en el dispositivo, sin cuenta y sin servidor.', 'Записи хранятся на устройстве, без аккаунта и сервера.', '录音保存在设备上，无需账号和服务器。', '録音はアカウントもサーバーもなしで端末に保存。'),
    'Projetos com gravação de referência, comparação nota a nota e linha de progresso.': ('Projects with a reference recording, note-by-note comparison and a progress line.', 'Proyectos con grabación de referencia, comparación nota a nota y línea de progreso.', 'Проекты с эталонной записью, сравнением по нотам и линией прогресса.', '带参考录音、逐音对比和进度线的项目。', '参考録音、1 音ずつの比較、進歩のラインがあるプロジェクト。'),
    'Interface que se adapta a celular, tablet e computador.': ('An interface that adapts to phone, tablet and computer.', 'Interfaz que se adapta a móvil, tableta y computadora.', 'Интерфейс подстраивается под телефон, планшет и компьютер.', '适配手机、平板和电脑的界面。', 'スマホ・タブレット・パソコンに合わせて変わるインターフェース。'),
    'VPS com Coolify, domínios e um celular antigo que virou servidor de Minecraft.': ('A VPS with Coolify, domains and an old phone turned into a Minecraft server.', 'VPS con Coolify, dominios y un móvil viejo convertido en servidor de Minecraft.', 'VPS с Coolify, домены и старый телефон, ставший сервером Minecraft.', '带 Coolify 的 VPS、域名，以及一台变成 Minecraft 服务器的旧手机。', 'Coolify の VPS、ドメイン、Minecraft サーバーにした古いスマホ。'),
    'Um celular antigo com Termux virou servidor de Minecraft Bedrock, com PowerNukkitX, para uns 10 amigos. O próximo passo é abrir para amigos de fora pela VPS, com lista de permitidos.': ('An old phone running Termux became a Minecraft Bedrock server, with PowerNukkitX, for about 10 friends. The next step is opening it to friends outside my network through the VPS, with an allowlist.', 'Un móvil viejo con Termux se convirtió en servidor de Minecraft Bedrock, con PowerNukkitX, para unos 10 amigos. El próximo paso es abrirlo a amigos de fuera a través de la VPS, con lista de permitidos.', 'Старый телефон с Termux стал сервером Minecraft Bedrock на PowerNukkitX примерно для 10 друзей. Следующий шаг — открыть доступ друзьям извне через VPS по белому списку.', '一台装有 Termux 的旧手机变成了 Minecraft Bedrock 服务器（PowerNukkitX），供大约 10 个朋友使用。下一步是通过 VPS 和白名单向外地朋友开放。', 'Termux を入れた古いスマホを、約 10 人の友だち向けの Minecraft Bedrock サーバー（PowerNukkitX）にしました。次は VPS と許可リストで外の友だちにも開放する予定です。'),
    "06 projetos": ("06 projects", "06 proyectos", "06 проектов", "06 个项目", "06 プロジェクト"),
    "caso": ("case", "caso", "кейс", "案例", "ケース"),
    "Stack": ("Stack", "Stack", "Стек", "技术栈", "スタック"),
    "A proposta": ("The idea", "La propuesta", "Идея", "构想", "コンセプト"),
    "Construção": ("How it's built", "Construcción", "Как устроено", "构建方式", "つくり"),
    "Minha participação": ("My role", "Mi participación", "Моя роль", "我的角色", "私の役割"),
    "O que o projeto reúne": ("What's inside", "Qué reúne el proyecto", "Что внутри", "项目内容", "プロジェクトの中身"),
    "Ferramentas": ("Tools", "Herramientas", "Инструменты", "工具", "ツール"),
    "projeto anterior": ("previous project", "proyecto anterior", "предыдущий проект", "上一个项目", "前のプロジェクト"),
    "próximo projeto": ("next project", "próximo proyecto", "следующий проект", "下一个项目", "次のプロジェクト"),
    "voltar aos": ("back to", "volver a", "назад к", "返回", "戻る:"),
    "estudos": ("studies", "estudios", "учёбе", "学习", "学習"),
    "ver os": ("see the", "ver los", "смотреть", "查看", "見る:"),
    "Abrir o Dialetto ↗": ("Open Dialetto ↗", "Abrir Dialetto ↗", "Открыть Dialetto ↗", "打开 Dialetto ↗", "Dialetto を開く ↗"),
    "Abrir o Cmovee ↗": ("Open Cmovee ↗", "Abrir Cmovee ↗", "Открыть Cmovee ↗", "打开 Cmovee ↗", "Cmovee を開く ↗"),
    "Abrir o Sonata ↗": ("Open Sonata ↗", "Abrir Sonata ↗", "Открыть Sonata ↗", "打开 Sonata ↗", "Sonata を開く ↗"),
    "Abrir o Octa ↗": ("Open Octa ↗", "Abrir Octa ↗", "Открыть Octa ↗", "打开 Octa ↗", "Octa を開く ↗"),
    "Código no GitHub ↗": ("Code on GitHub ↗", "Código en GitHub ↗", "Код на GitHub ↗", "GitHub 上的代码 ↗", "GitHub のコード ↗"),
    "Site do projeto ↗": ("Project website ↗", "Sitio del proyecto ↗", "Сайт проекта ↗", "项目网站 ↗", "プロジェクトのサイト ↗"),
    "Builds e automações no GitHub ↗": ("Builds and automation on GitHub ↗", "Builds y automatizaciones en GitHub ↗", "Сборки и автоматизация на GitHub ↗", "GitHub 上的构建与自动化 ↗", "GitHub のビルドと自動化 ↗"),
    "Ver o Agent Kit no GitHub ↗": ("See Agent Kit on GitHub ↗", "Ver Agent Kit en GitHub ↗", "Agent Kit на GitHub ↗", "在 GitHub 查看 Agent Kit ↗", "GitHub で Agent Kit を見る ↗"),
    "Ver o código no GitHub ↗": ("See the code on GitHub ↗", "Ver el código en GitHub ↗", "Код на GitHub ↗", "在 GitHub 查看代码 ↗", "GitHub でコードを見る ↗"),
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

T['Lucas Souza, dev júnior. Faço apps para iPhone e Android com React Native e Capacitor.'] = ('Lucas Souza, junior developer. I build apps for iPhone and Android with React Native and Capacitor.', 'Lucas Souza, desarrollador junior. Hago apps para iPhone y Android con React Native y Capacitor.', 'Лукас Соуза, junior-разработчик. Делаю приложения для iPhone и Android на React Native и Capacitor.', 'Lucas Souza，初级开发者。我用 React Native 和 Capacitor 开发 iPhone 和 Android 应用。', 'Lucas Souza、ジュニア開発者。React Native と Capacitor で iPhone・Android アプリを作っています。')
T['Faço apps mobile e cuido também da API,'] = ('I build mobile apps and also take care of the API,', 'Hago apps mobile y también me encargo de la API,', 'Делаю мобильные приложения и отвечаю также за API,', '我开发移动应用，也负责 API、', 'モバイルアプリを作り、API、')
T['do banco e do deploy.'] = ('the database and the deploy.', 'la base de datos y el deploy.', 'базу данных и деплой.', '数据库和部署。', 'データベース、デプロイも担当します。')
T['Mobile'] = ('Mobile', 'Mobile', 'Мобильные', '移动端', 'モバイル')
T['React Native no Monologue e Capacitor no Dialetto, no Sonata e no Cmovee.'] = ('React Native in Monologue, and Capacitor in Dialetto, Sonata and Cmovee.', 'React Native en Monologue y Capacitor en Dialetto, Sonata y Cmovee.', 'React Native в Monologue и Capacitor в Dialetto, Sonata и Cmovee.', 'Monologue 用 React Native，Dialetto、Sonata 和 Cmovee 用 Capacitor。', 'Monologue は React Native、Dialetto・Sonata・Cmovee は Capacitor。')
T['Front e back'] = ('Front and back', 'Front y back', 'Фронт и бэк', '前端和后端', 'フロントとバック')
T['Faço a interface, a API, o banco e o deploy. No Dialetto, o banco fica no Supabase e o áudio é processado num worker no Fly.io.'] = ('I build the interface, the API, the database and the deploy. In Dialetto, the database lives on Supabase and audio is processed by a worker on Fly.io.', 'Hago la interfaz, la API, la base de datos y el deploy. En Dialetto, la base de datos está en Supabase y el audio se procesa en un worker en Fly.io.', 'Делаю интерфейс, API, базу данных и деплой. В Dialetto база данных живёт в Supabase, а аудио обрабатывает воркер на Fly.io.', '我负责界面、API、数据库和部署。在 Dialetto 中，数据库放在 Supabase，音频由 Fly.io 上的 worker 处理。', '画面、API、データベース、デプロイまで作ります。Dialetto ではデータベースは Supabase、音声は Fly.io のワーカーで処理しています。')
T['Agentes de IA'] = ('AI agents', 'Agentes de IA', 'ИИ-агенты', 'AI 代理', 'AI エージェント')
T['Programo com agentes de IA. Eu escrevo o que precisa ser feito, eles implementam, e eu reviso e testo. Criei o Agent Kit para organizar isso.'] = ('I code with AI agents. I write what needs to be done, they implement it, and I review and test. I built Agent Kit to organize this.', 'Programo con agentes de IA. Yo escribo lo que hay que hacer, ellos lo implementan, y yo reviso y pruebo. Creé Agent Kit para organizar esto.', 'Пишу код с ИИ-агентами. Я описываю, что нужно сделать, они реализуют, а я проверяю и тестирую. Чтобы это упорядочить, я создал Agent Kit.', '我和 AI 代理一起编程。我写下需要做什么，它们来实现，我负责审查和测试。我做了 Agent Kit 来组织这个流程。', 'AI エージェントと開発します。やることを私が書き、エージェントが実装し、私がレビューとテストをします。その流れを整えるために Agent Kit を作りました。')
T['Antes de programar, trabalhei com comunicação visual numa marca de roupas. Por isso também faço o design dos meus apps.'] = ('Before programming, I worked in visual communication at a clothing brand. That is why I also design my own apps.', 'Antes de programar, trabajé en comunicación visual en una marca de ropa. Por eso también hago el diseño de mis apps.', 'До программирования я работал в визуальных коммуникациях в бренде одежды. Поэтому дизайн своих приложений я тоже делаю сам.', '在编程之前，我在一个服装品牌做视觉传达。所以我的应用也由我自己设计。', 'プログラミングの前は、アパレルブランドでビジュアルコミュニケーションの仕事をしていました。だから自分のアプリのデザインも自分でしています。')
T['O que tem no app'] = ("What's in the app", 'Qué tiene la app', 'Что есть в приложении', '应用里有什么', 'アプリの中身')
T['Skills e hooks para organizar o trabalho de agentes de código.'] = ('Skills and hooks to organize the work of coding agents.', 'Skills y hooks para organizar el trabajo de los agentes de código.', 'Skills и hooks, чтобы упорядочить работу агентов для кода.', '用 skills 和 hooks 组织编程代理的工作。', 'コーディングエージェントの作業を整える skills と hooks。')
T['Procuro minha primeira vaga como dev júnior, em mobile ou full stack. Pode me chamar por e-mail ou pelo LinkedIn.'] = ("I'm looking for my first junior developer role, in mobile or full stack. Feel free to reach me by email or on LinkedIn.", 'Busco mi primer empleo como desarrollador junior, en mobile o full stack. Puedes escribirme por e-mail o por LinkedIn.', 'Ищу первую работу junior-разработчиком в мобильной или full stack разработке. Пишите мне на почту или в LinkedIn.', '我在寻找第一份初级开发工作，方向是移动端或全栈。欢迎通过邮件或 LinkedIn 联系我。', 'モバイルかフルスタックで、ジュニア開発者として最初の仕事を探しています。メールか LinkedIn でお気軽にどうぞ。')

T['O Agent Kit nasceu do uso de agentes nos meus próprios projetos. São instruções e checagens que fazem o agente seguir um plano, corrigir os próprios erros pequenos e acompanhar o CI.'] = ('Agent Kit grew out of using agents in my own projects. It is a set of instructions and checks that make the agent follow a plan, fix its own small mistakes and keep track of CI.', 'Agent Kit nació del uso de agentes en mis propios proyectos. Son instrucciones y comprobaciones que hacen que el agente siga un plan, corrija sus propios errores pequeños y siga el CI.', 'Agent Kit появился из работы с агентами в моих собственных проектах. Это инструкции и проверки, которые заставляют агента следовать плану, исправлять свои мелкие ошибки и следить за CI.', 'Agent Kit 源于我在自己项目中使用代理的经验。它是一组指令和检查，让代理按计划工作、修正自己的小错误，并关注 CI。', 'Agent Kit は、自分のプロジェクトでエージェントを使う中で生まれました。エージェントが計画に沿って動き、自分の小さなミスを直し、CI を確認するための指示とチェックの集まりです。')
T['Criei o kit para os meus próprios projetos; o Sonata, por exemplo, é feito seguindo ele. Está no GitHub com documentação e instalação.'] = ('I built the kit for my own projects; Sonata, for example, is made following it. It is on GitHub with documentation and installation.', 'Creé el kit para mis propios proyectos; Sonata, por ejemplo, se hace siguiéndolo. Está en GitHub con documentación e instalación.', 'Я создал кит для своих проектов; например, Sonata делается по нему. Он есть на GitHub с документацией и установкой.', '我为自己的项目做了这个工具包，比如 Sonata 就是按照它开发的。它在 GitHub 上，附有文档和安装说明。', '自分のプロジェクトのためにこのキットを作りました。たとえば Sonata はこれに沿って作っています。ドキュメントとインストール手順付きで GitHub にあります。')
T['Uma música passa por várias versões até ficar pronta. No Dialetto, cada projeto guarda essas versões em ordem, e dá para compartilhar o que ainda está em andamento.'] = ('A song goes through many versions before it is finished. In Dialetto, each project keeps those versions in order, and you can share what is still in progress.', 'Una canción pasa por varias versiones hasta quedar lista. En Dialetto, cada proyecto guarda esas versiones en orden, y se puede compartir lo que todavía está en curso.', 'Песня проходит через много версий, прежде чем будет готова. В Dialetto каждый проект хранит эти версии по порядку, и можно делиться тем, что ещё в работе.', '一首歌在完成前会经历很多版本。在 Dialetto 中，每个项目按顺序保存这些版本，还可以分享仍在进行中的内容。', '曲は完成までにいくつものバージョンを経ます。Dialetto では各プロジェクトがそのバージョンを順番に保存し、作業中のものも共有できます。')
T['Fiz o Dialetto sozinho: a ideia, o design e o código. Uso agentes de IA para implementar, testar e revisar.'] = ('I made Dialetto on my own: the idea, the design and the code. I use AI agents to implement, test and review.', 'Hice Dialetto solo: la idea, el diseño y el código. Uso agentes de IA para implementar, probar y revisar.', 'Я сделал Dialetto сам: идею, дизайн и код. Использую ИИ-агентов для реализации, тестирования и проверки.', 'Dialetto 是我一个人做的：构想、设计和代码。我用 AI 代理来实现、测试和审查。', 'Dialetto はアイデアもデザインもコードも一人で作りました。実装、テスト、レビューには AI エージェントを使っています。')
T['Projetos com faixas e várias versões de cada uma.'] = ('Projects with tracks and several versions of each one.', 'Proyectos con pistas y varias versiones de cada una.', 'Проекты с треками и несколькими версиями каждого.', '包含曲目的项目，每首都有多个版本。', 'トラックごとに複数のバージョンを持つプロジェクト。')
T['Áudio que continua tocando com o celular bloqueado.'] = ('Audio that keeps playing with the phone locked.', 'Audio que sigue sonando con el móvil bloqueado.', 'Звук продолжает играть на заблокированном телефоне.', '手机锁屏后音频继续播放。', 'スマホをロックしても音声が再生され続けます。')
T['Compartilhamento com outras pessoas, com atualização em tempo real.'] = ('Sharing with other people, with real-time updates.', 'Compartir con otras personas, con actualización en tiempo real.', 'Совместный доступ для других людей с обновлением в реальном времени.', '与他人共享，实时更新。', 'ほかの人との共有と、リアルタイムの更新。')
T['Pensei o app, desenhei as telas e desenvolvo com agentes de IA. Testo no meu iPhone e tenho testes automáticos com o Maestro. O app sai na App Store entre janeiro e fevereiro de 2027.'] = ('I came up with the app, designed the screens and build it with AI agents. I test it on my iPhone and have automated tests with Maestro. The app comes out on the App Store between January and February 2027.', 'Pensé la app, diseñé las pantallas y la desarrollo con agentes de IA. La pruebo en mi iPhone y tengo pruebas automáticas con Maestro. La app sale en la App Store entre enero y febrero de 2027.', 'Я придумал приложение, нарисовал экраны и разрабатываю его с ИИ-агентами. Тестирую на своём iPhone, есть автотесты на Maestro. Приложение выйдет в App Store в январе–феврале 2027 года.', '我构思了这个应用，设计了界面，并与 AI 代理一起开发。我在自己的 iPhone 上测试，也有用 Maestro 写的自动化测试。应用将在 2027 年 1 月到 2 月间上架 App Store。', 'アプリを考え、画面をデザインし、AI エージェントと一緒に開発しています。自分の iPhone でテストし、Maestro の自動テストもあります。2027 年 1 月から 2 月の間に App Store で公開予定です。')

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
