# نشر موقع TapFix على Firebase Hosting (ببلاش)

افتح التيرمينال بمجلد `tapfix-site` ونفّذ:

```bash
firebase deploy --only hosting
```

(تسجيل الدخول موجود، وموقع `tapfix` محجوز جاهز تحت مشروعك — ما في داعي تنشئه.)

بعدها الموقع لايف على: **https://tapfix.co.il** (وكمان https://tapfix.web.app)

## تذكير قبل النشر الأول

- يوم نزول التطبيق: عبّي رابطي المتاجر بأول `site.js`، ونفس السطرين جوا `gen.py`. زر واتساب للزبون بيختفي لحاله لما الرابطين يكونوا موجودين.
- ✅ الدومين tapfix.co.il شغّال (28.12.2026)، و`SITE` بأول `gen.py` عليه.
- الصفحات `index.html` و`ar.html` و`en.html` و`ru.html` بيكتبها `gen.py`. لا تعدّلها بالإيد.
- ✅ أيقونة `icon.png` صارت TapFix (تحدّثت مع الريبراند 2026-07-19).
- لما يكون في إيرادات وتشتري دومين tapfix.co.il — بينربط على نفس الموقع من Firebase Console ‏← Hosting ‏← Add custom domain.
