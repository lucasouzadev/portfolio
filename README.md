# portfolio

Código do portfólio publicado em [ponto.club](https://ponto.club): HTML, CSS e JavaScript sem etapa de build, em `src/dist/`.

- `src/dist/index.html`: página inicial. As páginas de projeto ficam em `src/dist/projetos/`.
- `src/dist/night.css`: tema escuro (dez. 2026). Tirar o `<link>` dele volta ao tema creme de `identity.css`.
- `src/dist/pixel-title.js`: efeito de pixels na palavra em destaque do título; desligado quando o sistema pede menos movimento.
- `src/dist/locales/*.json`: traduções (inglês, espanhol, russo, chinês e japonês), chaveadas pelo texto em português. Depois de mudar um texto, atualize `tools/traducoes.py` e rode `python3 tools/traducoes.py`.
- `tools/calendario.py` e o workflow "Atualizar calendário": renovam `github-calendar.json` com as contribuições do perfil.

O site está na Vercel (projeto `lucas-souza-projetos`), com a pasta `src/dist` como saída.
