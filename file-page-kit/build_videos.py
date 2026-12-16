#!/usr/bin/env python3
"""Builds /learn-ai-free-videos/ people-file page (5 free YouTube videos to learn AI from zero, AR+EN, links)."""
import sys, pathlib, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import build2 as B
import re, html
E_ = html.escape; ROOT = pathlib.Path(__file__).parent.parent
def sec(i, title, inner): return f'<section id="s{i}"><h2>{B.AR(i)}. {E_(title)}</h2><div class="card">{inner}</div></section>'
def pr(label, text): return f'<div class="lab">{E_(label)}</div>{B.pbox(text)}'
def go(url, txt): return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def fin(pg, slug):
    pg = pg.replace('href="../../../library/"', 'href="../library/"')
    pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
    out = ROOT / slug; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
SLUG = 'learn-ai-free-videos'
Y = 'https://www.youtube.com/watch?v='
C = [
 ('ChatGPT للمبتدئين', Y + 'sFVYR_KalBI', 'قناة Rawaa | رواء · ١٢ دقيقة · بالعربي',
  [('دليل شامل لاستخدام ChatGPT من الصفر', 'A full beginner guide to using ChatGPT from zero'),
   ('ابدأ فيه إذا أول مرة تستخدم الذكاء الاصطناعي', 'Start here if this is your first time with AI')]),
 ('Prompting 101', Y + 'ysPbXH0LpIE', 'قناة Anthropic (مالكة Claude) · ٢٥ دقيقة · بالإنجليزي',
  [('يعلمك شلون تصيغ الأوامر بالضبط', 'Teaches you exactly how to write prompts'),
   ('من الشركة اللي سوت Claude نفسها', 'From the company that makes Claude')]),
 ('AI Agent والفرق بينه وبين LLM', Y + 'J5HaXOTy16g', 'قناة AI Plus (محمد الشامي) · ٢٤ دقيقة · بالعربي',
  [('أسهل شرح لوكلاء الذكاء الاصطناعي', 'The easiest explanation of AI agents'),
   ('تفهم الفرق بين الوكيل والنموذج اللغوي', 'Understand the difference between an agent and a language model')]),
 ('AI Agent Hallucination', Y + 'bNRhppHct54', 'قناة IBM Technology · ١١ دقيقة · بالإنجليزي',
  [('شنو يعني هلوسة وكلاء الذكاء الاصطناعي', 'What AI agent hallucination means'),
   ('وليش لازم تنتبه لها بشغلك', 'And why you need to watch for it in your work')]),
 ('Large Language Models explained briefly', Y + 'LPZh9BOjkQs', 'قناة 3Blue1Brown · ٨ دقايق · بالإنجليزي',
  [('شرح أعمق شوي لشلون يشتغل ChatGPT', 'A slightly deeper look at how ChatGPT works'),
   ('بالرسوم وبشكل بسيط', 'With visuals, kept simple')]),
]
body = '<p class="lead" style="margin-top:22px">٥ فيديوات مجانية على يوتيوب تعلمك الذكاء الاصطناعي من الصفر. شوفها بالترتيب، وكل وحدة تحتها رابطها.</p>'
sects = []
for i, (name, url, meta, st) in enumerate(C, 1):
    inner = f'<span class="tg">{B.E_(meta)}</span>' + B.steps(st) + pr('رابط الفيديو · Video link', url) + go(url, 'افتح الفيديو بيوتيوب ←')
    body += sec(i, name, inner); sects.append((f's{i}', f'{B.AR(i)}. {name}'))
body += '<p class="hint">كل الفيديوات مجانية على يوتيوب من قنوات أصحابها. احفظ الصفحة وارجع لها.</p>'
pg = B.page('٥ فيديوات تعلمك AI من الصفر مجاناً', 'ملف مجاني', '٥ فيديوات تعلمك <em>AI مجاناً</em>',
            'من الصفر وبدون فلوس. روابط الفيديوات الخمسة على يوتيوب بالترتيب.', sects, body,
            'الفيديوات ملك قنوات أصحابها على يوتيوب. © حمد الخضري @hmdalkhudhari', slug=SLUG, cprompt=B.CPR(SLUG))
fin(pg, SLUG)
