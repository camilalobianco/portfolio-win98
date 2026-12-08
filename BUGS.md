# 🐛 Lista de Bugs — Blog Win98

Checklist de bugs/melhorias. Marcador: `[FE]` = camada visual (agente `win98-design`),
`[BE]` = backend/Flask (fora do escopo do agente de design).

> Prioridades: **P0** quebra o mobile · **P1** bug funcional · **P2** qualidade/manutenção · **P3** polish

## 🔴 P0 — Quebram o mobile

- [x] **1.** `[FE]` `work.html` sem `<meta viewport>` → renderiza em largura desktop no celular. `api/templates/work.html:3-10`
- [x] **2.** `[FE]` `.scrollable { max-width: 150vw }` → scroll horizontal forçado. `api/static/style/base.css:63`
- [x] **3.** `[FE]` Corpo do post com indentação fixa gigante (`padding: 0 3em`, `margin-left: 9em`, `h1 40px`) e **zero media query** em `post.css`. `api/static/style/post.css:36-43,101-114`
- [x] **4.** `[FE]` `.blog-post { width: 120%; width: fit-content }` (regra dupla + overflow). `api/static/style/base.css:89-95`
- [x] **5.** `[FE]` `main { height: calc(100vh - 28px); overflow:hidden }` → usar `100dvh` p/ não cortar no mobile. `api/static/style/desktop.css:14-17`

## 🟠 P1 — Bugs funcionais

- [x] **6.** `[BE]` Rota `/post/` casa por `endswith` (colisão de sufixo). `api/index.py:58-62`
- [x] **7.** `[FE]` Shadowing de `window` quebra limites das janelas de erro. `api/templates/error.html:22`, `welcome.html`
- [x] **8.** `[FE]` `href="\desktop"` (barra invertida). `api/templates/footer.html:8`
- [x] **9.** `[BE]` Sem `@app.errorhandler(404)` nem template 404 temático. `api/index.py`
- [x] **10.** `[FE]` Minimizar em home/work agora funciona de verdade (salva aba na taskbar via url /home e /work; Close remove). `home.html`, `work.html`, `footer.html`
- [x] **11.** `[FE]` `<button>` dentro de `<a>` (HTML inválido). `api/templates/work.html:33-35`

- [x] **28.** `[FE]` Fonte "Windows" não carregava em desktop.html/work.html (faltava stylesheet.css) → rodapé/desktop em fonte errada. `desktop.html`, `work.html`

## 🟡 P2 — Qualidade / manutenção / performance

- [x] **12.** `[FE]` `overlay.css` referenciado mas inexistente (404). `api/templates/home.html:16`
- [x] **13.** `[FE]` `navigation.js` é código morto (não referenciado). `api/static/js/navigation.js`
- [x] **14.** `[FE]` `welcome.html`: `makeDraggable`/`createErrorWindow`/`showErrors` nunca chamados.
- [x] **15.** `[FE]` `<head>` duplicado em todos os templates (sem `base.html`) + Google Fonts pesado na home. `home.html:8`
- [x] **16.** `[FE]` 98.css via `unpkg.com` sem versão fixada (cópia local em `node_modules` sem uso).
- [x] **17.** `[BE]` `print()` de debug na rota `/work`. `api/index.py:43,46`
- [x] **18.** `[FE]` Seletor global `p { font-size: 25px }` colide com `.blog-post p`. `api/static/style/post.css:15-17`
- [x] **19.** `[FE]` `#008081` vs `#008080` (teal inconsistente). `base.css:12` vs `desktop.css:6`
- [x] **20.** `[FE]` `error.html`: `alt="warning";"` malformado + sem `width/height`. `api/templates/error.html:43`
- [x] **21.** `[BE]` `FLATPAGES_AUTO_RELOAD: True` em produção. `api/index.py:12`
- [x] **22.** `[BE]` `codehilite` sem Pygments no `requirements.txt`. `api/index.py:13`

## 🔵 P3 — Polish / incompleto

- [x] **23.** `[FE]` `lang="en"` com conteúdo em PT.
- [x] **24.** `[FE]` Ícones "Internet Explorer" e "Songs" apontam pra `#`. `desktop.html:38,43`
- [x] **25.** `[FE]` `alt` descritivos; **Maximize agora funciona** (maximiza/restaura via JS no base.html).
- [x] **26.** Capas hotlinkadas (gstatic/reddit) podem sumir.
- [x] **27.** README é boilerplate da Vercel.
