from flask import Flask, render_template, abort
from datetime import date
from werkzeug.middleware.proxy_fix import ProxyFix
from flask_flatpages import FlatPages
from markupsafe import Markup
import os
import re
import yaml

# Assets imutáveis (imagens, fontes, áudio) ganham cache longo no browser, para
# que reabrir abas não rebaixe os mesmos arquivos. CSS/JS ficam de fora (cache
# padrão, com revalidação) para que mudanças de design apareçam na hora.
_CACHEABLE = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg',
              '.woff', '.woff2', '.ttf', '.mp3')


class CachedFlask(Flask):
    def get_send_file_max_age(self, filename):
        if filename and filename.lower().endswith(_CACHEABLE):
            return 60 * 60 * 24 * 30  # 30 dias
        return super().get_send_file_max_age(filename)


app = CachedFlask(__name__,
    static_url_path='',
    static_folder='static')

# Na Vercel o app roda atrás de proxy: sem isto, url_for(_external=True) gera
# http:// e a imagem de prévia (og:image) sai com o esquema errado.
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)


# As imagens das galerias vêm do corpo markdown (![]()), então não dá pra marcar
# loading="lazy" no template. Este filtro injeta lazy/async em todo <img> do HTML
# já renderizado — assim as fotos fora da tela não travam a abertura do post.
@app.template_filter('lazy_imgs')
def lazy_imgs(html):
    out = re.sub(r'<img\b(?![^>]*\bloading=)',
                 '<img loading="lazy" decoding="async"', html)
    return Markup(out)
    
app.config.update({
    'FLATPAGES_EXTENSION': '.md',
    'FLATPAGES_ROOT': 'content',
    # Liga o auto-reload no dev local e desliga em produção (a Vercel define VERCEL=1)
    'FLATPAGES_AUTO_RELOAD': os.environ.get('VERCEL') is None,
    'FLATPAGES_MARKDOWN_EXTENSIONS': ['extra', 'codehilite']
})

pages = FlatPages(app)


# Ano corrente no rodapé (antes era "© 2024" fixo no footer.html).
@app.context_processor
def inject_year():
    return {'current_year': date.today().year}


def _published_posts():
    posts = [p for p in pages if p.meta.get('published') and p.path.startswith('posts/')]
    return sorted(posts, reverse=True, key=lambda p: p.meta['date'])

@app.route('/')
@app.route('/desktop')
def desktop():
    # A janela Welcome abre a cada carregamento; a regra fica no JS do desktop.html.
    return render_template('desktop.html')

@app.route('/songs')
def songs():
    return render_template('songs.html')

@app.route('/home')
def home():
    # "My Computer" = lado pessoal: tudo que não é projeto (category: project).
    personal = [p for p in _published_posts() if p.meta.get('category') != 'project']
    return render_template('home.html', articles=personal)

@app.route('/projects')
def projects():
    # Projects = só o que a Camila fez nos empregos (group: work), contado em
    # texto: o trabalho em si é propriedade das empresas e não é publicado.
    work = [p for p in _published_posts()
            if p.meta.get('category') == 'project' and p.meta.get('group') == 'work']
    return render_template('projects.html', projects=work)

@app.route('/work')
def work():
    # "Work" agora é o currículo profissional da Camila, não mais uma lista de
    # posts. O conteúdo vem de content/work_cv.yaml (fonte única, bilíngue).
    cv_path = os.path.join(app.root_path, 'content', 'work_cv.yaml')
    with open(cv_path, encoding='utf-8') as f:
        cv = yaml.safe_load(f)
    return render_template('work.html', cv=cv)

@app.route('/error')
def error():
    return render_template('error.html')

def _render_post(post):
    # Post despublicado (published: false) some do site, inclusive pela URL direta.
    if not post.meta.get('published'):
        abort(404)
    # Experiências profissionais (group: work) têm layout próprio, com cabeçalho,
    # números em destaque e stack; o resto usa o documento simples.
    template = 'project.html' if post.meta.get('group') == 'work' else 'post.html'
    return render_template(template, post=post)


@app.route('/post/<path:path>')
def page(path):
    clean_path = path.replace('.md', '')

    # Caminho completo (ex.: posts/tamagotchi) resolve direto por lookup O(1).
    post = pages.get(clean_path)
    if post is not None:
        return _render_post(post)

    # Fallback só para o slug (ex.: about_me, vindo dos ícones do desktop). O '/'
    # na frente garante fronteira de segmento, evitando que 'about_me' case com
    # 'foo_about_me'.
    for post in pages:
        if post.path.endswith('/' + clean_path):
            return _render_post(post)

    return abort(404)


@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404



if __name__ == "__main__":
    app.run(debug=True)
