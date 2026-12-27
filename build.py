"""Generate the eight pages in English and French. Run with Python 3 and Jinja2."""
import json
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parent
SRC = ROOT / '_site_src'
DOMAIN = 'https://jeanbarre.eu'
GENERAL = 'corpus_fictions_gallica_raffine'
PAGES = ['index', 'publications', 'talks', 'all_talks', 'teaching',
         GENERAL, 'corpus_aventures', 'corpus_policier']
MENU = [('index','Home','Accueil'), ('publications','Publications','Publications'),
        ('projects','Projects','Projets'), ('talks','Talks','Communications'),
        ('teaching','Teaching','Enseignement'), (GENERAL,'Corpus','Corpus')]
SIBLINGS = {'corpus_aventures': 'corpus_policier', 'corpus_policier': 'corpus_aventures'}
LABELS = {'corpus_aventures': {'fr': 'Roman d’aventures', 'en': 'Adventure fiction'},
          'corpus_policier': {'fr': 'Roman policier', 'en': 'Detective fiction'}}

def route(page, lang):
    if page.startswith('corpus_'):
        return ('/en' if lang == 'en' else '') + '/phd/' + page + '.html'
    prefix = '/fr/' if lang == 'fr' else '/'
    return prefix if page == 'index' else prefix + 'html/' + page + '.html'

def load(name):
    return json.loads((SRC / name).read_text(encoding='utf-8'))

env = Environment(loader=FileSystemLoader(SRC), autoescape=True, undefined=StrictUndefined,
                  variable_start_string='[[=', variable_end_string='=]]',
                  block_start_string='[%', block_end_string='%]')
env.policies['json.dumps_kwargs'] = dict(ensure_ascii=False, separators=(',', ':'))
texts = load('textes.json')
outputs = {'style.css': (SRC / 'style.css').read_text(encoding='utf-8')}
for lang in ('en', 'fr'):
    paths = {p:route(p,lang) for p in PAGES}
    paths['projects'] = paths['index'] + '#projects'
    strings = {key: pair[lang] for key,pair in texts.items()}
    for page in PAGES:
        corpus = page.startswith('corpus_')
        sibling = SIBLINGS.get(page)
        urls = {code:route(page,code) for code in ('en','fr')}
        urls['x-default'] = urls['en']
        result = env.get_template(page+'.html').render(
            page=page, lang=lang, other='fr' if lang=='en' else 'en', paths=paths,
            urls=urls, domain=DOMAIN, menu=MENU, t=strings, corpus=corpus,
            sibling=sibling, sibling_label=LABELS[sibling][lang] if sibling else '',
            data=load(page+'.json') if corpus else None)
        dest = urls[lang].lstrip('/') + ('index.html' if page=='index' else '')
        outputs[dest] = result.strip()+'\n'
for dest, content in outputs.items():
    path = ROOT / dest
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(content,encoding='utf-8')
print('Generated 16 HTML pages and style.css')
