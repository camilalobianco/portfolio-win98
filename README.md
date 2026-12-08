# Blog Win98 — Camila Lobianco

Blog pessoal com a estética do **Windows 98**: a navegação imita um desktop antigo
(ícones, janelas que abrem/minimizam/fecham, taskbar com botão Start). Feito em Flask
com posts em Markdown e deploy na Vercel.

## Stack

- **[Flask 3](https://flask.palletsprojects.com/)** — servidor web
- **[Flask-FlatPages](https://flask-flatpages.readthedocs.io/)** — posts em Markdown com frontmatter (sem banco de dados)
- **[98.css](https://jdan.github.io/98.css/)** — componentes visuais Windows 98 (janelas, title bars, botões)
- **Pygments** — syntax highlight em blocos de código (extensão `codehilite`)
- Deploy serverless na **Vercel**

## Estrutura

```
api/
├── index.py              # app Flask: rotas e config
├── templates/            # templates Jinja (desktop, home, work, post, footer...)
├── content/              # conteúdo em Markdown
│   ├── posts/            # posts: pessoais -> My Computer (/home); category: project -> Projects (/projects)
│   ├── work_cv.yaml      # currículo bilíngue -> Resume (/work)
│   └── pages/            # páginas fixas    -> About Me, Contact
└── static/
    ├── style/            # CSS (base, desktop, home, post, footer, header...)
    ├── fonts/            # fonte "Windows" (@font-face em stylesheet.css)
    ├── js/               # JS auxiliar
    └── img/              # imagens dos posts
```

## Rotas

| Rota | Descrição |
|------|-----------|
| `/` | Desktop com a janela **Welcome** aberta (apresentação + atalhos). Ela abre a cada carregamento, inclusive no reload |
| `/desktop` | Desktop; a Welcome abre em visita nova ou reload, mas não ao voltar de outra janela do site |
| `/work` | **Resume**: currículo bilíngue (`content/work_cv.yaml`). `?lang=en` abre em inglês, `?print=1` abre a impressão (Salvar PDF) |
| `/projects` | **Projects**: as experiências profissionais (posts com `category: project` e `group: work`), em inglês, contadas em texto. O trabalho em si é das empresas e não é publicado |
| `/home` | **My Computer**: posts pessoais + atalho do Lofi Player |
| `/songs` | Lofi Player |
| `/post/<path>` | Um post/página individual |
| `/error` | Easter egg de erro |

## Rodando localmente

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python api/index.py               # sobe em http://127.0.0.1:5000 (debug, auto-reload)
```

Em modo debug o auto-reload está ligado (editar um `.md` ou template aparece ao dar
refresh). Em produção (Vercel, que define `VERCEL=1`) o auto-reload fica desligado.

## Escrevendo um post

Crie um `.md` em `content/posts/` com o frontmatter abaixo. Posts com
`published: false` somem do site, inclusive pela URL direta.

Para uma página em **Projects**, acrescente `category: project` e `group: work`. Essas
páginas usam o template `project.html`, que lê do frontmatter `company`, `role`,
`period`, `summary`, `highlights` (lista de `{value, label}`; o primeiro também aparece
na lista da pasta) e `stack` (lista de tecnologias). Exemplo em
`content/posts/llm_juridico_lbca.md`. Post comum:

```markdown
---
title: Título do Post
date: 2025-01-02
published: true
path: slug_do_post
cover: https://.../imagem.png   # opcional; URL ou caminho em /img/...
---

# Título do Post

Conteúdo em Markdown...
```

- `published: false` esconde o post da listagem.
- A listagem ordena por `date` (mais recente primeiro).
- Imagens locais vão em `api/static/img/<pasta>/` e são referenciadas por `/img/<pasta>/arquivo.jpg`.

## Deploy (Vercel)

O `vercel.json` reescreve todas as rotas para `api/index.py` (WSGI). O deploy é
automático a partir do repositório na Vercel; `requirements.txt` instala as dependências.

## Bugs e tarefas

Veja [`BUGS.md`](BUGS.md) para a lista priorizada de correções e melhorias.
