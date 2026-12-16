#!/usr/bin/env python3
"""Builds /claude-trading/ : Alpha Vantage connector for Claude + free key + broker signup (AR+EN, copy buttons).
Sources: mcp.alphavantage.co (Claude connector steps), alphavantage.co/support (free key, 25 req/day). Checked 2026-12-16."""
import re, pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape
ROOT = pathlib.Path(__file__).parent.parent
AR = B.AR
def go(url, txt): return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def cbox(t): return f'<div class="pr code"><p dir="ltr">{E_(t)}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{title}</h2><div class="card">{inner}</div></section>'

BROKER = 'https://my.em-markets.com/register/forex/live?parentRef=14672&agRef=10199'

s1 = (B.steps([
  ('افتح صفحة المفتاح المجاني وسجّل ببياناتك', 'Open the free key page and fill in your details'),
  ('انسخ المفتاح (API key) اللي يطلع لك واحفظه، بتحتاجه بالخطوة الجاية', 'Copy the API key you get and keep it, you need it in the next step'),
  ('المجاني ٢٥ طلب باليوم. كافي للتجربة وتحليل كم سهم', 'The free plan gives 25 requests per day. Enough to try it and analyse a few stocks')])
  + go('https://www.alphavantage.co/support/#api-key', 'احصل على مفتاحك المجاني ←'))

s2 = (B.steps([
  ('افتح إعدادات الكونكترز بـClaude (ويب أو تطبيق الكمبيوتر: Settings ← Connectors)', 'Open Connectors in Claude (web, or Settings → Connectors in the desktop app)'),
  ('اضغط «Add» فوق يمين، واختر «Browse connectors»', 'Click "Add" at the top right and choose "Browse connectors"'),
  ('اكتب Alpha Vantage بالبحث واضغط على «Alpha Vantage MCP Server»', 'Search "Alpha Vantage" and click the "Alpha Vantage MCP Server" tile'),
  ('اضغط «Connect» فوق يمين', 'Click "Connect" at the top right'),
  ('الصق مفتاحك بصفحة التوثيق اللي تفتح، واضغط «Authorize Access»', 'Paste your key in the authentication page that opens and click "Authorize Access"'),
  ('انتهى. افتح محادثة جديدة بـClaude وجرب الأمر تحت', 'Done. Open a new Claude chat and try the prompt below')])
  + '<p class="hint">حسب Alpha Vantage: يشتغل مع أي حساب Claude مجاني أو مدفوع. إذا بغيت تغير المفتاح بعدين: افصل الكونكتر وارجع اربطه.</p>'
  + go('https://claude.ai/new#settings/customize-connectors', 'افتح إعدادات الكونكترز ←')
  + go('https://claude.ai/customize/connectors/directory/alpha-vantage', 'صفحة Alpha Vantage بدليل كلود ←'))

s3 = (B.steps([
  ('الصق الأمر الأول وشوف إن البيانات توصل', 'Paste the first prompt and check the data comes through'),
  ('بعدها جرب التحليل. وإذا مؤشر ما طلع، غالباً يحتاج خطة مدفوعة عند Alpha Vantage', 'Then try the analysis. If an indicator does not return, it likely needs a paid Alpha Vantage plan')])
  + '<div class="lab">أول أمر · First prompt</div>' + B.pbox("Give me last week's OHLCV data for IBM")
  + '<div class="lab">تحليل · Analysis</div>' + B.pbox('حلل لي سهم IBM: اسحب آخر الأسعار ومؤشر RSI وآخر الأخبار، وقول لي بالعربي البسيط شنو تقول لي الأرقام. وبدون ما تعطيني نصيحة شراء أو بيع.\nAnalyse IBM: pull the latest prices, RSI and recent news, and explain in simple language what the numbers say. No buy or sell advice.')
  + '<p class="hint">الأداة تعرض بيانات وتحليل، مو توصية مالية. القرار والمخاطرة عليك.</p>')

s4 = (B.steps([
  ('افتح رابط التسجيل المجاني من الزر تحت', 'Open the free signup link with the button below'),
  ('عبّي بياناتك وسوّ حسابك', 'Fill in your details and create your account'),
  ('ابدأ بشي صغير، وإذا الوسيط يوفر حساب تجريبي استخدمه أول قبل أي مبلغ حقيقي', 'Start small, and if the broker offers a demo account use it first before any real money')])
  + go(BROKER, 'تسجيل مجاني للتداول ←')
  + '<p class="hint">التداول فيه مخاطرة وممكن تخسر فلوسك. هذا مو نصيحة مالية، ولا تتداول بمبلغ ما تتحمل خسارته. تأكد من شروط الوسيط وتراخيصه بنفسك قبل ما تودع.</p>')

FIX = [('الكونكتر ما يطلع بالبحث؟ حدّث التطبيق أو جرب من claude.ai بالمتصفح', 'Connector not in search? Update the app or try claude.ai in the browser'),
       ('رسالة خطأ عن المفتاح؟ افصل الكونكتر وارجع اربطه والصق المفتاح من جديد', 'Key error? Disconnect the connector, reconnect and paste the key again'),
       ('ما طلع رقم أو مؤشر؟ يمكن خلص حد الـ٢٥ طلب باليوم، أو المؤشر يحتاج خطة مدفوعة', 'No number or indicator? You may have hit the 25 requests per day limit, or the indicator needs a paid plan')]
SRC = [('Alpha Vantage MCP (الرسمي)', 'https://mcp.alphavantage.co/'), ('مفتاح Alpha Vantage المجاني', 'https://www.alphavantage.co/support/#api-key'),
       ('الريبو الرسمي', 'https://github.com/alphavantage/alpha_vantage_mcp')]

body = ('<p class="lead" style="margin-top:22px">ثلاث خطوات: مفتاح مجاني، ربطه بـClaude، وجرب أول أمر. وآخر شي رابط التسجيل المجاني للتداول.</p>'
        + sec(1, '١. خذ مفتاحك المجاني · Get your free key', s1)
        + sec(2, '٢. اربط Alpha Vantage بـClaude · Connect it to Claude', s2)
        + sec(3, '٣. جرب أول أمر · Try your first prompt', s3)
        + sec(4, '٤. تسجيل مجاني للتداول · Free trading signup', s4)
        + f'<section id="s5"><h2>إذا ما اشتغل · If it does not work</h2><div class="card">{B.steps(FIX)}</div></section>'
        + '<section id="s6"><h2>المصادر · Sources</h2><div class="card">' + ''.join(go(u, n + ' ←') for n, u in SRC) + '</div></section>')
sects = [('s1','١. المفتاح المجاني'),('s2','٢. الربط بـClaude'),('s3','٣. أول أمر'),('s4','٤. تسجيل التداول'),('s5','إذا ما اشتغل'),('s6','المصادر')]
pg = B.page('Claude والتداول', 'ملف حصري للمجتمع', '<em>Claude</em> يحلل لك السوق ببلاش',
            'اربط Alpha Vantage بـClaude بخطوات رسمية، وجرب التحليل. الخطوات عربي وإنجليزي.', sects, body,
            'الخطوات من صفحة Alpha Vantage الرسمية، آخر فحص ١٦ ديسمبر ٢٠٢٦. محتوى تعليمي وليس نصيحة مالية. © حمد الخضري @hmdalkhudhari',
            slug='claude-trading', cprompt=B.CPR('claude-trading'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'claude-trading'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
