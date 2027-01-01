"""Build the public examples with a disposable database, never the user's history."""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from app import app, REVIEWS

out = Path(sys.argv[1])
out.mkdir(exist_ok=True)
(out / '.nojekyll').touch()
for name in ['desk.css','account.css','history.js','bridge.svg','crossing.svg','mark.svg']:
    shutil.copy(Path('static') / name, out)
for photo in Path('static').glob('*.jpg'):
    shutil.copy(photo, out)
base = '/vendor-model-approval/'
def links(html):
    return re.sub(r'href="/(about|history|reviews|founders)?(?=[?"])',
                  lambda m: 'href="' + base + (m[1] or 'dashboard') + '.html', html
                  ).replace('/static/',base).replace('Local workspace','Browser demo')

def page(name, html):
    html = links(html).replace('<head>', '<head><script defer src="browser.js?v=6"></script>')
    (out / (name+'.html')).write_text(html,encoding='utf8')

with tempfile.TemporaryDirectory() as tmp:
    app.config.update(DATABASE=Path(tmp)/'examples.db', TESTING=True, PUBLIC_GUIDE=True)
    c = app.test_client()
    from flask import render_template
    with app.test_request_context('/'):
        guide = render_template('signin_preview.html', guide=True)
        (out / 'signin.html').write_text(links(guide), encoding='utf8')
    page('founders',c.get('/founders').text)
    page('index',c.get('/about').text)
    page('about',c.get('/about').text)
    page('reviews',c.get('/reviews').text.replace('Each run saves a separate result in SQLite on this computer.', 'These examples use precomputed results from artificial payments. History stays in this browser.'))
    for name,url in [('dashboard','/'),('history','/history')]:
        html=c.get(url).text
        page(name,html)
    examples={}
    for slug,(title,_) in REVIEWS.items():
        res=c.post('/preview/'+slug)
        assert res.status_code==200
        body=res.text.split('<div class="ref">')[0]+'</section>'
        result=re.search('class="outcome ([a-z]+)"',body)[1].capitalize()
        examples[slug]=[title,result,body]
    (out/'browser.js').write_text('const examples = '+json.dumps(examples)+';\n'+Path('static/browser.js').read_text(encoding='utf8'),encoding='utf8')
src=Path('static/desk.js').read_text()
src=src[:src.index('    const response')] + """    const html = examples[slug][2];
""" + src[src.index('    const doc'):]
src=src.replace("el('result').replaceChildren(result);","""el('result').replaceChildren(result);
    saveExample(slug);""")
(out/'desk.js').write_text(src,encoding='utf8')
