#!/usr/bin/env python3
"""Builds /claude-chatgpt/ : Claude + ChatGPT sharing one Obsidian vault (motion 36).
Sources checked 2026-12-20: obsidian.md/help/connectors, Karpathy LLM Wiki gist (gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)."""
import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def pbox(t, code=False): return f'<div class="pr{" code" if code else ""}"><p dir="auto">{"<br>".join(E_(l) for l in t.split(chr(10)))}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
OBS = 'https://obsidian.md/download'
CON = 'https://obsidian.md/help/connectors'
GIST = 'https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f'
CLAUDE_PL = 'https://claude.ai/customize/plugins/id/a38fa062-ebd3-48e0-9a0a-1875a6e94ad5%40anthropic-plugin-directory'
GPT_PL = 'https://chatgpt.com/plugins/plugins_6aee4fde227881919d61b034b1c31096'
body = '<p class="lead" style="margin-top:22px">مجلد واحد ملاحظات على جهازك، وClaude وChatGPT يقرون منه ويكتبون فيه. اللي يتعلمه واحد يعرفه الثاني. الأدوات: Obsidian (مجاني) + إضافة Obsidian الرسمية.</p>'
body += sec(1, 'الأدوات · What you need',
  B.steps([('برنامج Obsidian (مجاني)', 'Obsidian app (free)'),
           ('حساب Claude، وللخطوة ٤ تحتاج Claude Code (اشتراك مدفوع)', 'A Claude account; step 4 needs Claude Code (paid plan)'),
           ('حساب ChatGPT', 'A ChatGPT account')])
  + go(OBS, 'حمّل Obsidian ←'))
body += sec(2, 'سوّ المجلد · Create the vault',
  B.steps([('نزّل Obsidian وافتحه ثم اضغط Create new vault', 'Install and open Obsidian, then choose Create new vault'),
           ('سمّه مثلاً My Brain واختر مكانه بجهازك', 'Name it, e.g. My Brain, and pick a location on your computer'),
           ('داخله سوّ ٣ مجلدات: Raw و Wiki و Output', 'Inside it create 3 folders: Raw, Wiki and Output')])
  + '<p class="hint">Raw = كل شي تكتبه أو تجمعه عن نفسك وشغلك. Wiki = يكتبه الـAI. Output = الإجابات والتقارير. · Raw = your own notes and sources. Wiki = written by the AI. Output = answers and reports.</p>')
body += sec(3, 'عبّي Raw · Fill Raw',
  B.steps([('اكتب داخل Raw كل شي عنك وعن مشروعك: أهدافك، عملاءك، خدماتك، قراراتك', 'Write into Raw everything about you and your business: goals, clients, services, decisions'),
           ('كل فكرة بملف نصي صغير (.md) أحسن من ملف ضخم', 'One small .md file per idea works better than one huge file')])
  + '<p class="hint">كل ما زادت المعلومات صارت الإجابات أدق. · The more you add, the better the answers.</p>')
body += sec(4, 'خلّ Claude Code يبني الويكي · Let Claude Code build the wiki',
  B.steps([('افتح Claude Code داخل مجلد الـvault', 'Open Claude Code inside the vault folder'),
           ('الصق الأمر تحت', 'Paste the prompt below')])
  + pbox('اقرأ كل الملفات داخل مجلد Raw وحوّلها إلى ويكي داخل مجلد Wiki: لكل موضوع أو شخص أو مشروع صفحة، والصفحات مربوطة ببعض بـ[[wikilinks]]، وملف index.md فيه فهرس بكل الصفحات وسطر ملخص لكل واحدة. لا تعدّل شي داخل Raw. اكتب القواعد اللي تمشي عليها بملف CLAUDE.md.\nRead every file in Raw and compile it into a wiki in the Wiki folder: one page per topic, person or project, cross-linked with [[wikilinks]], plus an index.md that lists every page with a one-line summary. Never edit Raw. Write the rules you follow in a CLAUDE.md file.')
  + '<p class="hint">هذي الطريقة من فكرة «LLM Wiki» لأندريه كارباثي: الـAI يبني الويكي ويحدّثه، وأنت تضيف المصادر وتسأل. · This is Andrej Karpathy\'s "LLM Wiki" pattern: the AI writes and maintains the wiki; you add sources and ask.</p>'
  + go(GIST, 'فكرة كارباثي الأصلية ←'))
body += sec(5, 'نصّب إضافة Obsidian على Claude · Add the Obsidian plugin to Claude',
  B.steps([('افتح صفحة Obsidian بدليل إضافات Claude الرسمي', 'Open Obsidian in the official Claude plugin directory'),
           ('أضفها لحسابك', 'Add it to your account'),
           ('إذا تستخدم Claude Code بالأوامر، شغّل الأمرين تحت', 'If you use the Claude Code CLI, run the two commands below')])
  + go(CLAUDE_PL, 'إضافة Obsidian بـClaude ←')
  + pbox('claude plugin marketplace add obsidianmd/obsidian-skills\nclaude plugin install obsidian@obsidian-skills', True)
  + '<p class="hint">للتحديث لاحقاً: claude plugin update obsidian@obsidian-skills · To update later: claude plugin update obsidian@obsidian-skills</p>')
body += sec(6, 'نصّب إضافة Obsidian على ChatGPT · Add the Obsidian plugin to ChatGPT',
  B.steps([('افتح صفحة Obsidian بدليل إضافات ChatGPT', 'Open Obsidian in the ChatGPT plugin directory'),
           ('أضفها لحسابك', 'Add it to your account')])
  + go(GPT_PL, 'إضافة Obsidian بـChatGPT ←')
  + '<p class="hint">الإضافة تشتغل بـChatGPT وCodex. · The plugin works in ChatGPT and Codex.</p>')
body += sec(7, 'جرّب الاثنين · Try both',
  B.steps([('اطلب من Claude: ضيف ملاحظة جديدة بمجلد Raw وحدّث الويكي', 'Ask Claude to add a new note to Raw and update the Wiki'),
           ('افتح ChatGPT واسأله عن نفس المعلومة، لازم يلقاها لأنه يقرأ من نفس المجلد', 'Open ChatGPT and ask about that same fact; it reads from the same folder')])
  + pbox('أضف ملاحظة بمجلد Raw عن آخر قرار اتخذته بمشروعي، ثم حدّث صفحات الويكي واللي يخصها وفهرس index.md.\nAdd a note to Raw about my latest project decision, then update the related Wiki pages and index.md.')
  + '<p class="hint">ملاحظة: إضافة Obsidian الرسمية تعلّم الـAI يكتب ويقرأ ملفات Obsidian، والـAI لازم يقدر يوصل لمجلد الـvault بجهازك. · The official plugin teaches the AI Obsidian file formats; the AI still needs access to your vault folder.</p>'
  + go(CON, 'الصفحة الرسمية للـConnectors ←'))
sects = [('s1','١. الأدوات'),('s2','٢. المجلد'),('s3','٣. Raw'),('s4','٤. الويكي'),('s5','٥. Claude'),('s6','٦. ChatGPT'),('s7','٧. جرّب')]
pg = B.page('Claude + ChatGPT بعقل واحد', 'ملف حصري للمجتمع', 'خلّ <em>Claude</em> يتكلم مع <em>ChatGPT</em>',
            'مجلد Obsidian واحد يقرون منه الاثنين. الخطوات عربي وإنجليزي.', sects, body,
            'الخطوات من صفحة Obsidian الرسمية (obsidian.md/help/connectors) وفكرة LLM Wiki لأندريه كارباثي، آخر فحص ٢٠ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='claude-chatgpt', cprompt=B.CPR('claude-chatgpt'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT/'claude-chatgpt'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
