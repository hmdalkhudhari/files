#!/usr/bin/env python3
"""Builds /claude-fbi/ : sources for carousel «محادثة مع Claude تنتهي بالاعتقال» (reel ejazmedia.iq DhEPBwcCCAY). Facts from press reports checked 2026-12-19."""
import pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
body = '<p class="lead" style="margin-top:22px">خبر الرجل اللي هدد بمحادثة مع Claude وانقبض عليه: الملخص وروابط المصادر.</p>'
body += sec(1, 'شنو صار · What happened',
  B.steps([('رجل عمره ٢٥ بسان أنطونيو، تكساس، كتب لـClaude تهديد بقتل يهود بكنيس قريب من بيته', 'A 25-year-old man in San Antonio, Texas, allegedly sent Claude a threat to kill Jews at a nearby synagogue'),
           ('Anthropic بلّغت مركز التهديدات الوطني التابع للـFBI', 'Anthropic reported it to the FBI National Threat Operation Center'),
           ('الـFBI حوّل المعلومة لمركز استخبارات بشرطة سان أنطونيو، وتتبعوا الحساب بالإيميل وعنوان الـIP', 'The FBI passed it to a San Antonio police fusion center, which traced the account by email and IP address'),
           ('انقبض عليه والتهمة: تهديد إرهابي (جناية من الدرجة الثالثة)', 'He was arrested and charged with making a terroristic threat (third-degree felony)')])
  + '<p class="hint">هذي اتهامات مو حكم، والمحكمة هي اللي تقرر. · These are allegations, not a verdict.</p>')
body += sec(2, 'المصادر · Sources',
  go('https://www.ynetnews.com/jewish-world/article/bjg6l0oxqe', 'Ynet News ←')
  + go('https://www.jpost.com/diaspora/antisemitism/article-917981', 'The Jerusalem Post ←')
  + go('https://forward.com/news/868788/anthropic-claude-ai-synagogue-san-antonio/', 'The Forward ←')
  + go('https://www.israelhayom.com/2026/12/13/san-antonio-synagogue-threat-arrest/', 'Israel Hayom ←')
  + go('https://tpr.org/criminal-justice/2026-12-11/ai-company-reports-san-antonio-synagogue-shooting-threat-made-via-chatbot-leading-to-arrest', 'Texas Public Radio ←'))
body += sec(3, 'السؤال المفتوح · The open question',
  '<p class="hint" style="margin-top:0">التقارير ما وضحت إذا الكشف كان آلي أو بمراجعة بشرية. · Reports do not make clear whether detection was automated or human review.</p>')
sects = [('s1','١. شنو صار'),('s2','٢. المصادر'),('s3','٣. السؤال')]
pg = B.page('محادثة مع Claude تنتهي بالاعتقال', 'ملف حصري للمجتمع', 'محادثة مع Claude <em>تنتهي بالاعتقال</em>',
            'الخبر وروابط المصادر. عربي وإنجليزي.', sects, body,
            'المعلومات من تقارير صحفية، آخر فحص ١٩ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='claude-fbi', cprompt=B.CPR('claude-fbi'))
import re
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT/'claude-fbi'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
