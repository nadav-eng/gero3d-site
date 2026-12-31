import re,glob,sys,os,html
from urllib.parse import quote
os.chdir(sys.argv[1])
EN="we'll let you know when Gero casts are open for orders"
HE='נעדכן אתכם כשאפשר יהיה להזמין גבסי Gero'
R=[
# EN patients form
(r"Gero casts are fitted by clinics that work with us\. Tell us which clinic or doctor treats you, and we'll contact them about offering Gero\. We'll also let you know if there is a Gero clinic near you\.","Gero casts are not open for orders right now. Tell us which clinic or doctor treats you, and "+EN+"."),
(r"We contact the clinic, not you, unless you ask","We contact your clinic only if you ask us to"),
(r'<p class="label blue">Ask your clinic</p>','<p class="label blue">Patient waitlist</p>'),
(r"we'll ask them about offering Gero, and let you know if there is a Gero clinic near you",EN),
(r"we'll ask them about offering Gero",EN),(r"we'll ask them about it",EN),
(r"We'll contact them about offering Gero, and let you know if there is a Gero clinic near you",EN[0].upper()+EN[1:]),
(r"we will contact them",EN),(r"we will reach out to them",EN),
(r"how to request a Gero clinic near you","where things stand with Gero"),
(r'(href="/patients/#ask-your-clinic">)Ask your clinic',r'\1Join the patient list'),
(r"<h2>Want a Gero cast\?</h2>","<h2>Interested in a Gero cast?</h2>"),
(r"Patient referral: a clinic to contact","Patient waitlist"),
(re.escape(quote("Clinics can get a free pilot here",safe='')),quote("Gero casts are not open for orders right now, but clinics can join the waitlist here",safe='')),
(re.escape(quote("Would you consider offering it?",safe='')),quote("Would it be of interest to you?",safe='')),
# EN others
(r"<td>Available\. ","<td>Not open for orders right now. "),
(r"Offer personalized casts at your clinic","3D-printed casts for clinics"),
(r"Gero gives your team an iPhone app and a production network, with no special hardware\. You scan, we design and print, and your patients get a light, water-resistant cast made for them\.","Gero combines an iPhone scanning app, design software and 3D printing, with no special hardware. The result is a light, water-resistant cast designed for one patient. Gero casts are not open for orders right now."),
(r"runs orders, clinics, payments and patient notifications","is built to manage orders, clinics, payments and patient notifications"),
(r"from scanning to printing to delivery with no friction","from a scan to a design to a printed cast, with no friction"),
(r"to arrange demos and pilots that you ask about","to update you about the waitlist you joined"),
(r"follow up on any demo or pilot you asked about","update you about the waitlist you joined"),
# HE
(r"גבסי Gero מותאמים בקליניקות שעובדות איתנו\. ספרו לנו איזו קליניקה או איזה רופא מטפלים בכם, ואנחנו נפנה אליהם כדי להציע להם את Gero\. נעדכן אתכם גם אם יש קליניקה של Gero קרוב אליכם\.","אי אפשר להזמין כרגע גבסי Gero. ספרו לנו איזו קליניקה או איזה רופא מטפלים בכם, ו"+HE+"."),
(r"אנחנו פונים לקליניקה, לא אליכם, אלא אם תבקשו","אנחנו פונים לקליניקה רק אם תבקשו"),
(r'<p class="label blue">שאלו בקליניקה</p>','<p class="label blue">רשימת המתנה למטופלים</p>'),
(r"אנחנו נפנה אליהם כדי להציע להם את Gero, ונעדכן אתכם אם יש קליניקה של Gero קרוב אליכם",HE),
(r"ואנחנו נפנה אלי(ה|הם) (ונעדכן אתכם אם יש קליניקה של Gero קרוב אליכם|כדי להציע ל(ה|הם) את Gero)","ו"+HE),
(r"ואנחנו נפנה אלי(הם|ה)","ו"+HE),
(r'(href="/he/patients/#ask-your-clinic">)שאלו בקליניקה',r'\1הצטרפות לרשימת המטופלים'),
(r"<h2>רוצים גבס Gero\?</h2>","<h2>מתעניינים בגבס Gero?</h2>"),
(r"הפניה ממטופל: קליניקה לפנות אליה","רשימת המתנה למטופלים"),
(re.escape(quote("לקליניקות יש פיילוט חינם כאן",safe='')),quote("אי אפשר להזמין כרגע, אבל קליניקות יכולות להצטרף לרשימת ההמתנה כאן",safe='')),
(re.escape(quote("אולי תשקלו להציע את זה?",safe='')),quote("זה יכול לעניין אתכם?",safe='')),
(r"<td>זמין\. ","<td>אי אפשר להזמין כרגע. "),
(r"<h1>גבסים מותאמים אישית בקליניקה שלכם</h1>","<h1>גבס מודפס בתלת מימד לקליניקות</h1>"),
(r'Gero נותנת לצוות שלכם אפליקציה לאייפון ורשת ייצור, בלי חומרה מיוחדת\. אתם סורקים, אנחנו מתכננים ומדפיסים, והמטופלים מקבלים (<a href="/he/3d-printed-cast/">גבס מודפס בתלת מימד</a>), קל ועמיד במים, שנבנה בדיוק בשבילם\.',r'Gero משלבת אפליקציית סריקה לאייפון, תוכנת תכנון והדפסה, בלי חומרה מיוחדת. התוצאה היא \1, קל ועמיד במים, שמתוכנן למטופל אחד. אי אפשר להזמין כרגע גבסי Gero.'),
(r"מערכת Serverless מנהלת הזמנות","מערכת Serverless שנבנתה לניהול הזמנות"),
(r"עובר מסריקה, להדפסה ולמשלוח, בלי","עובר מסריקה לתכנון ולגבס מודפס, בלי"),
(r"הקשר ותיאום ההדגמה ב","הקשר ורשימת ההמתנה ב"),
(r"ולתאם הדגמה או פיילוט אם ביקשתם","ולעדכן אתכם לגבי רשימת ההמתנה שאליה נרשמתם"),
(r"ובהדגמה או בפיילוט שביקשתם","וכדי לעדכן אתכם לגבי רשימת ההמתנה"),
]
n=[0]*len(R)
for f in glob.glob('**/*.html',recursive=True):
    if f.startswith(('app','he/app')):continue
    t=o=open(f,encoding='utf8').read()
    for i,(a,b) in enumerate(R):
        t,k=re.subn(a,b,t); n[i]+=k
        if "'" in a:
            t,k=re.subn(a.replace("'","&#x27;"),b.replace("'","&#x27;"),t); n[i]+=k
    if t!=o: open(f,'w',encoding='utf8').write(t)
for i,k in enumerate(n):
    if not k: print('UNUSED',R[i][0][:100])
