# Run it in this folder, with the TapFix repository beside it.
# Writes index.html (Hebrew), ar.html, en.html, ru.html, site.js, sitemap.xml and robots.txt.
# Each language has its own address, so a shared link and a search result show its own words.
import json,re
from urllib.parse import quote
R='../'; tr=open(R+'TapFix/TapFix/TapFix/Translations.swift',encoding='utf8').read()
L=['he','ar','en','ru']
# The address in link previews and for search engines. Change it to https://tapfix.co.il the day that domain opens, and run this again.
SITE='https://tapfix.co.il'
def app(k): v=re.findall(r'"%s": "((?:[^"\\]|\\.)*)"'%re.escape(k),tr); assert len(v)==4,(k,len(v)); return v
TR=[('plumbing','אינסטלציה'),('electric','חשמל'),('hvac','מיזוג אוויר'),('carpentry','נגרות'),('painting','צביעה'),('tiling','ריצוף'),('phones','טלפונים'),('appliances','מכשירי חשמל'),('locks','מנעולן'),('shutters','תריסים'),('other','אחר')]
# one short line each, without the app's "snap and send" endings
EX={'plumbing':['נזילה? סתימה?','تسريب؟ انسداد؟','A leak? A clog?','Протечка? Засор?'],'electric':['קצר? שקע שרוף?','ماس كهربائي؟ مقبس محروق؟','A short? A burnt socket?','Замыкание? Сгоревшая розетка?'],
'hvac':['המזגן מטפטף או לא מקרר?','المكيّف يسرّب أو لا يبرّد؟','Dripping or not cooling?','Капает или не холодит?'],'carpentry':['דלת עקומה? ארון שבור?','باب مائل؟ خزانة مكسورة؟','Crooked door? Broken cabinet?','Кривая дверь? Сломанный шкаф?'],
'painting':['קיר מתקלף? רטיבות?','جدار متقشّر؟ رطوبة؟','Peeling wall? Damp?','Облезшая стена? Сырость?'],'tiling':['אריח שבור? מרצפות שהתרוממו?','بلاطة مكسورة؟ بلاط منفوخ؟','Broken tile? Loose floor?','Треснула плитка? Отошла от пола?'],
'phones':['מסך שבור? סוללה חלשה?','شاشة مكسورة؟ بطارية ضعيفة؟','Broken screen? Weak battery?','Разбит экран? Слабая батарея?'],'appliances':['מכונת כביסה? מקרר? תנור?','غسالة؟ ثلاجة؟ فرن؟','Washing machine? Fridge? Oven?','Стиральная машина? Холодильник? Духовка?'],
'locks':['ננעלתם בחוץ? צילינדר תקוע?','أُغلق الباب وأنت في الخارج؟ قفل عالق؟','Locked out? Stuck lock?','Захлопнулась дверь? Заело замок?'],'shutters':['תריס תקוע? חלון לא נסגר?','شبّاك عالق؟ درفة لا تُغلق؟','Stuck shutter? Window won’t close?','Заело жалюзи? Не закрывается окно?'],
'other':['מדף שנפל, ידית רופפת, כל דבר אחר','رف وقع، مقبض مرتخٍ، أو أي شيء آخر','A fallen shelf, a loose handle, anything else','Упавшая полка, шаткая ручка, всё остальное']}
T={
'page':['TapFix | משהו התקלקל? צלמו, וטכנאי מהאזור יתקשר','TapFix | تعطّل شيء عندك؟ صوّر، ويتصل بك فنّي من منطقتك','TapFix | Something broke? Take a photo, a local technician calls you','TapFix | Что-то сломалось? Сфотографируйте, и мастер вам позвонит'],
'skip':['דילוג לתוכן','الانتقال إلى المحتوى','Skip to the content','Перейти к содержанию'],
'language':['שפה','اللغة','Language','Язык'],
'h1':app('welcome.title'),
'sub':['צלמו את הבעיה. טכנאי מהאזור יתקשר אליכם. ללקוחות השימוש בחינם.','صوّر المشكلة، ويتصل بك فنّي من منطقتك. الاستخدام مجاني للزبائن.','Take a photo of it. A technician from your area will call you. Free for customers.','Сфотографируйте поломку. Вам позвонит мастер из вашего района. Для клиентов бесплатно.'],
'send':['שלחו תמונה בוואטסאפ','إرسال صورة عبر واتساب','Send a photo on WhatsApp','Отправить фото в WhatsApp'],
'sendNote':['הפרטים עוברים לטכנאי אחרי שאתם מאשרים.','ننقل تفاصيلك إلى فنّي بعد موافقتك.','Your details go to a technician after you agree.','Ваши данные передаются мастеру после вашего согласия.'],
'sendText':['שלום, משהו התקלקל אצלי. אני שולח/ת תמונה. היישוב שלי: ','مرحبًا، تعطّل شيء عندي. سأرسل صورة. بلدتي: ','Hello, something broke at my place. I am sending a photo. My town: ','Здравствуйте, у меня что-то сломалось. Отправляю фото. Мой город: '],
'soon':['בקרוב ב-App Store וב-Google Play','قريبًا على App Store و Google Play','Coming soon to the App Store and Google Play','Скоро в App Store и Google Play'],
'iphone':['הורדה לאייפון','تنزيل للآيفون','Get it for iPhone','Скачать для iPhone'],'android':['הורדה לאנדרואיד','تنزيل لأندرويد','Get it for Android','Скачать для Android'],
'pro':app('welcome.techBtn'),
'tradesTitle':['מה אפשר לתקן','ما الذي يمكن إصلاحه','What can be repaired','Что можно починить'],
'howTitle':['איך זה עובד','كيف يعمل TapFix','How it works','Как это работает'],
's1':['מצלמים את התקלה','صوّر المشكلة','Photograph the problem','Снимаете поломку'],
's1p':['עד 5 תמונות, כמה מילים והיישוב שלכם. בלי הרשמה.','حتى 5 صور، بضع كلمات وبلدتك. دون تسجيل.','Up to 5 photos, a few words and your town. No sign-up.','До 5 фото, пара слов и ваш город. Без регистрации.'],
's2':['הבקשה מגיעה לטכנאים באזור','يصل الطلب إلى الفنّيين في المنطقة','Your request reaches technicians nearby','Заявка приходит мастерам рядом'],
's2p':['לטכנאים מהתחום הנכון, שעובדים ביישוב שלכם.','إلى فنّيين في المجال المناسب يعملون في بلدتك.','To technicians in the right field who work in your town.','Мастерам нужной специальности, которые работают в вашем городе.'],
's3':['טכנאי מתקשר','يتصل بك فنّي','A technician calls','Мастер звонит'],
's3p':['באפליקציה רואים מי לקח את הבקשה ואיך דירגו אותו. המחיר והמועד נקבעים ביניכם.','ترى في التطبيق من استلم الطلب وكيف قيّمه الزبائن. السعر والموعد يُتفق عليهما بينكما.','The app shows who took the request and how customers rated them. Price and time are agreed between you.','В приложении видно, кто взял заявку и как его оценили. Цену и время вы обсуждаете напрямую.'],
'proTitle':['טכנאים? העבודות מהאזור מגיעות לטלפון','هل أنت فنّي؟ الأعمال في منطقتك تصل إلى هاتفك','Technicians? Jobs near you come to your phone','Вы мастер? Заказы рядом приходят на телефон'],
'proSub':['בוחרים תחומים ואזור עבודה, ומקבלים התראה על כל בקשה מתאימה.','اختر المجالات ومنطقة العمل، ويصلك إشعار بكل طلب مناسب.','Choose your fields and work area, and get an alert for every request that fits.','Выберите специальности и район, и получайте уведомление о каждой подходящей заявке.'],
'p1':['רואים את התקלה בתמונות עוד לפני ההחלטה','ترى العطل بالصور قبل أن تقرّر','See the problem in photos before you decide','Поломка видна на фото ещё до решения'],
'p2':['מדברים ישירות עם הלקוח','تتحدّث مع الزبون مباشرة','Talk to the customer directly','Общаетесь с клиентом напрямую'],
'p3':['כל עבודה טובה מוסיפה דירוג לכרטיס שלכם','كل عمل جيد يضيف تقييمًا إلى بطاقتك','Every good job adds a rating to your card','Каждая хорошая работа добавляет оценку в вашу карточку'],
'p4':['בוחרים בקשה ומשלמים עליה בקרדיטים, והמחיר מוצג לפני הקנייה','تختار الطلب وتدفع ثمنه بالكريديت، والسعر ظاهر قبل الشراء','Choose a request and pay for it with credits, with the price shown first','Выбираете заявку и платите за неё кредитами, цена видна заранее'],
'join':['הצטרפות בוואטסאפ','الانضمام عبر واتساب','Join on WhatsApp','Написать в WhatsApp'],
'joinText':['שלום, אני בעל מקצוע ואשמח להצטרף ל-TapFix','مرحبًا، أنا صاحب مهنة وأرغب بالانضمام إلى TapFix','Hello, I am a technician and would like to join TapFix','Здравствуйте, я мастер и хочу присоединиться к TapFix'],
'askTitle':['שאלות','أسئلة','Questions','Вопросы'],
'q1':['כמה זה עולה ללקוח?','كم يكلّف ذلك الزبون؟','What does it cost a customer?','Сколько это стоит клиенту?'],
'a1':['שליחת בקשה בחינם. על התיקון משלמים ישירות לטכנאי, לפי מה שסיכמתם.','إرسال الطلب مجاني. ثمن الإصلاح يُدفع للفنّي مباشرة، حسب الاتفاق بينكما.','Sending a request is free. The repair is paid directly to the technician, as you agreed.','Отправить заявку бесплатно. За ремонт вы платите напрямую мастеру, как договорились.'],
'q2':['מי הטכנאים?','من هم الفنّيون؟','Who are the technicians?','Кто эти мастера?'],
'a2':['בעלי מקצוע עצמאיים. כל חשבון מאושר על ידינו לפני שהוא רואה בקשות, והלקוחות מדרגים אחרי העבודה.','أصحاب مهن مستقلون. نوافق على كل حساب قبل أن يرى الطلبات، والزبائن يقيّمون بعد انتهاء العمل.','Independent professionals. We approve every account before it sees requests, and customers rate after the job.','Независимые специалисты. Мы одобряем каждый аккаунт, прежде чем он увидит заявки, а клиенты ставят оценку после работы.'],
'q3':['מי מקבל את מספר הטלפון שלי?','من يحصل على رقم هاتفي؟','Who gets my phone number?','Кто получает мой номер телефона?'],
'a3':['הטכנאים שלקחו את הבקשה שלכם, עד שלושה.','الفنّيون الذين استلموا طلبك، حتى ثلاثة.','The technicians who took your request, up to three.','Мастера, которые взяли вашу заявку, не больше трёх.'],
'q4':['באילו אזורים זה עובד?','في أي مناطق يعمل؟','Where does it work?','Где это работает?'],
'a4':['אפשר לשלוח בקשה מכל יישוב בארץ. מתחילים בצפון: עכו, הקריות, חיפה והסביבה.','يمكن إرسال طلب من كل بلدة في البلاد. نبدأ من الشمال: عكا، الكريوت، حيفا والمنطقة.','You can send a request from any town in Israel. We start in the north: Acre, the Krayot, Haifa and around.','Заявку можно отправить из любого города Израиля. Начинаем с севера: Акко, Крайот, Хайфа и окрестности.'],
'q5':['ומה אם העבודה לא הייתה טובה?','وماذا لو لم يكن العمل جيدًا؟','What if the work was not good?','А если работа сделана плохо?'],
'a5':['מדרגים את הטכנאי, והדירוג נכנס לממוצע שלו. מהאפליקציה אפשר גם לדווח עליו או לחסום אותו.','تقيّم الفنّي، ويدخل التقييم في معدّله. ويمكن أيضًا الإبلاغ عنه أو حظره من التطبيق.','Rate the technician, and it counts in their average. In the app you can also report or block them.','Поставьте оценку, она войдёт в средний балл мастера. В приложении можно также пожаловаться на него или заблокировать.'],
'q6':['כמה זה עולה לטכנאי?','كم يكلّف ذلك الفنّي؟','What does it cost a technician?','Сколько это стоит мастеру?'],
'a6':['לקיחת בקשה עולה קרדיטים, והמחיר מוצג לפני הקנייה. מקבלים את פרטי הלקוח, אבל אין הבטחה שהעבודה תיסגר. קונים קרדיטים באפליקציה, והם לא פגים.','استلام الطلب يكلّف كريديت، والسعر ظاهر قبل الشراء. تحصل على تفاصيل الزبون، ولا يضمن ذلك الحصول على العمل. يُشترى الكريديت داخل التطبيق ولا تنتهي صلاحيته.','Taking a request costs credits, and the price is shown before you buy. You get the customer’s details, but the job itself is not guaranteed. Credits are bought in the app and do not expire.','Заявка стоит кредиты, цена видна до покупки. Вы получаете данные клиента, но сам заказ не гарантирован. Кредиты покупаются в приложении и не сгорают.'],
'privacy':['מדיניות פרטיות','سياسة الخصوصية','Privacy policy','Политика конфиденциальности'],'terms':['תנאי שימוש','شروط الاستخدام','Terms of use','Условия использования'],
'access':['הצהרת נגישות','بيان إتاحة الوصول','Accessibility','Доступность'],'by':['TapFix מופעלת על ידי Khalid Hathot, ישראל','TapFix بإدارة Khalid Hathot، إسرائيل','TapFix is run by Khalid Hathot, Israel','TapFix управляет Khalid Hathot, Израиль'],
'shotForm':['טופס הבקשה באפליקציה, עם תמונה של התקלה','نموذج الطلب في التطبيق مع صورة العطل','The request form in the app, with a photo of the problem','Форма заявки в приложении с фото поломки'],
'shotHome':['מסך הבית באפליקציה: שני טכנאים קיבלו את הבקשה','الشاشة الرئيسية في التطبيق: فنّيان استلما الطلب','The home screen in the app: two technicians took the request','Главный экран приложения: заявку взяли два мастера'],
'shotTaken':['כרטיסי הטכנאים שלקחו את הבקשה, עם הדירוג שלהם','بطاقات الفنّيين الذين استلموا الطلب مع تقييماتهم','Cards of the technicians who took the request, with their ratings','Карточки мастеров, взявших заявку, с их оценками'],
'shotArea':['בחירת יישוב וטווח עבודה באפליקציה','اختيار البلدة ونطاق العمل في التطبيق','Choosing a town and a work radius in the app','Выбор города и радиуса работы в приложении'],
}
for s,he in TR: T['t.'+s]=app('cat.'+he); T['x.'+s]=EX[s]
for k,v in T.items(): assert len(v)==4,k
PATH={'he':'/','ar':'/ar','en':'/en','ru':'/ru'}; NAME={'he':'עברית','ar':'العربية','en':'English','ru':'Русский'}
alternate='\n'.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PATH[l]}">' for l in L)+f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
def write(i,l):
  d='rtl' if l in('he','ar') else 'ltr'
  own='' if l=='he' else f' data-page="{l}"'  # the Hebrew address still opens in the visitor's language
  share=f'share-{l}.jpg' if l in('he','ar') else 'share.jpg'
  options=''.join(f'<option value="{x}"{" selected" if x==l else ""}>{NAME[x]}</option>' for x in L)
  wa=lambda k:'https://wa.me/972549696545?text='+quote(T[k][i],safe="!'()*")
  h=lambda k:T[k][i].replace('&','&amp;').replace('"','&quot;')
  t=lambda tag,k,a='':f'<{tag}{a} data-t="{k}">{h(k)}</{tag}>'
  shot=lambda name,k,cls='phone',lazy=' loading="lazy"':f'<img class="{cls}" data-shot="{name}" data-alt="{k}" src="img/{name}-{l}.webp" alt="{h(k)}" width="540" height="1174"{lazy}>'
  trades='\n'.join(f'      <li><img src="img/{s}.webp" alt="" width="720" height="405" loading="lazy">{t("h3","t."+s)}{t("p","x."+s)}</li>' for s,_ in TR)
  steps='\n'.join(f'      <li>{shot(n,k)}{t("h3",f"s{n_}")}{t("p",f"s{n_}p")}</li>' for n_,(n,k) in enumerate([('form','shotForm'),('home','shotHome'),('taken','shotTaken')],1))
  faq='\n'.join(f'      <details><summary data-t="q{n_}">{h(f"q{n_}")}</summary>{t("p",f"a{n_}")}</details>' for n_ in range(1,7))
  page=f'''<!DOCTYPE html>
<html lang="{l}" dir="{d}"{own}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T['page'][i]}</title>
<meta name="description" content="{h('sub')}">
<meta name="theme-color" content="#2563EB">
<link rel="canonical" href="{SITE}{PATH[l]}">
{alternate}
<link rel="icon" type="image/png" href="icon.png">
<link rel="apple-touch-icon" href="icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TapFix">
<meta property="og:title" content="{h('h1')}">
<meta property="og:description" content="{h('sub')}">
<meta property="og:url" content="{SITE}{PATH[l]}">
<meta property="og:image" content="{SITE}/img/{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="site.css">
</head>
<body>
{t('a','skip',' class="skip" href="#main"')}
<header class="bar"><div class="wrap">
  <a class="logo" href="{PATH[l]}" aria-label="TapFix"><img src="icon.png" alt="" width="40" height="40"><span>Tap<b>Fix</b></span></a>
  <select id="lang" data-label="language" aria-label="{h('language')}">{options}</select>
</div></header>

<main id="main">
  <div class="first">
    <div class="words"><div dir="{d}" data-dir>
      {t('h1','h1')}
      {t('p','sub')}
      <div class="actions">
        <a class="button main" id="iphone" data-t="iphone" hidden>{h('iphone')}</a>
        <a class="button main" id="android" data-t="android" hidden>{h('android')}</a>
        <a class="button main" id="send" data-t="send" href="{wa('sendText')}">{h('send')}</a>
        {t('p','sendNote',' class="note" id="sendNote"')}
        {t('div','soon',' class="soon" id="soon"')}
        {t('a','pro',' class="button line" href="#technicians"')}
      </div>
    </div></div>
    <div class="photo"><img src="img/hero.webp" alt="" width="941" height="1672" fetchpriority="high"></div>
  </div>

  <section class="wrap">
    {t('h2','tradesTitle')}
    <ul class="trades">
{trades}
    </ul>
  </section>

  <section class="wrap">
    {t('h2','howTitle')}
    <ol class="steps">
{steps}
    </ol>
  </section>

  <section class="pros" id="technicians"><div class="wrap">
    <div class="words">
      {t('h2','proTitle')}
      {t('p','proSub')}
      <ul>{t('li','p1')}{t('li','p2')}{t('li','p3')}{t('li','p4')}</ul>
      <a class="button dark" id="join" data-t="join" href="{wa('joinText')}">{h('join')}</a>
    </div>
    <div class="shot">{shot('area','shotArea')}</div>
  </div></section>

  <section class="wrap">
    {t('h2','askTitle')}
    <div class="questions">
{faq}
    </div>
  </section>
</main>

<footer><div class="wrap">
  <nav>{t('a','terms',' href="terms?lang='+l+'"')}{t('a','privacy',' href="privacy?lang='+l+'"')}{t('a','access',' href="accessibility?lang='+l+'"')}<a href="mailto:support@tapfix.co.il" dir="ltr">support@tapfix.co.il</a></nav>
  {t('p','by')}
</div></footer>
<script src="site.js"></script>
</body>
</html>
'''
  open('index.html' if l=='he' else l+'.html','w',encoding='utf8').write(page); return len(page)
sizes=[write(i,l) for i,l in enumerate(L)]
open('sitemap.xml','w',encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{p}</loc></url>\n' for p in PATH.values())+'</urlset>\n')
open('robots.txt','w',encoding='utf8').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
words={l:{k:v[i] for k,v in T.items()} for i,l in enumerate(L)}
js='''/* The day the app is in the stores: fill in these two lines, and the buttons appear. */
const APP_STORE_URL = "";
const GOOGLE_PLAY_URL = "";
const WHATSAPP = "972549696545";

/* Written by gen.py, together with index.html. Change the words there. */
const WORDS = '''+json.dumps(words,ensure_ascii=False,indent=1)+''';

const byId = (id) => document.getElementById(id);
const query = new URLSearchParams(location.search);
// ?src=poster on a poster, ?src=instagram in a profile: the WhatsApp message then starts with [poster], so we know what works
const source = /^[a-z0-9-]{1,20}$/.test(query.get("src") || "") ? query.get("src") : "";
const whatsapp = (text) => `https://wa.me/${WHATSAPP}?text=${encodeURIComponent((source ? `[${source}] ` : "") + text)}`;
function show(lang) {
  const words = WORDS[lang], rtl = lang === "he" || lang === "ar";
  document.documentElement.lang = lang;
  document.documentElement.dir = rtl ? "rtl" : "ltr";
  document.title = words.page;
  document.querySelectorAll("[data-t]").forEach((e) => { e.textContent = words[e.dataset.t]; });
  document.querySelectorAll("[data-dir]").forEach((e) => { e.dir = rtl ? "rtl" : "ltr"; });
  document.querySelectorAll("[data-label]").forEach((e) => { e.setAttribute("aria-label", words[e.dataset.label]); });
  document.querySelectorAll("[data-shot]").forEach((e) => { e.src = `img/${e.dataset.shot}-${lang}.webp`; e.alt = words[e.dataset.alt]; });
  document.querySelectorAll("footer a[data-t]").forEach((e) => { e.search = `?lang=${lang}`; });
  byId("lang").value = lang;
  byId("join").href = whatsapp(words.joinText);
  byId("send").href = whatsapp(words.sendText);
}
for (const [id, url] of [["iphone", APP_STORE_URL], ["android", GOOGLE_PLAY_URL]]) if (url) { byId(id).href = url; byId(id).hidden = false; }
// Until the app is in both stores, a customer can already send a photo on WhatsApp
for (const id of ["soon", "send", "sendNote"]) byId(id).hidden = Boolean(APP_STORE_URL && GOOGLE_PLAY_URL);
// In one of them already: "coming soon" names both stores, and would stand under a button that works
if (APP_STORE_URL || GOOGLE_PLAY_URL) byId("soon").hidden = true;

const KEY = "tapfix-lang"; // the terms and privacy pages read it too
const known = (l) => (l && WORDS[l] ? l : null);
let saved = null;
try { saved = localStorage.getItem(KEY); } catch { /* a private window may refuse */ }
show(known(document.documentElement.dataset.page) || known(query.get("lang")) || known(saved)
  // Search engines read with an English browser. For them this address is the Hebrew page, as it says it is
  || (/bot|crawl|spider|Google-InspectionTool/i.test(navigator.userAgent.replace(/cubot/gi, "")) ? "he" : known((navigator.language || "").slice(0, 2))) || "he");
byId("lang").addEventListener("change", (e) => {
  const lang = e.target.value;
  try { localStorage.setItem(KEY, lang); } catch { /* the address carries the choice */ }
  location.href = (lang === "he" ? "/?lang=he" : `/${lang}`) + (source ? `${lang === "he" ? "&" : "?"}src=${source}` : "");
});
'''
open('site.js','w',encoding='utf8').write(js); print('written',sizes,len(js))
