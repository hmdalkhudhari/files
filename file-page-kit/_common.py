import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
def write(slug, title, kicker, h1, sub, sects, body, fine):
    pg = B.page(title, kicker, h1, sub, sects, body, fine, slug=slug, cprompt=B.CPR(slug))
    pg = pg.replace('href="../../../library/"', 'href="../library/"')
    pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
    out = ROOT/slug; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
