# ملفات شغل رجال الفجر (فرع work)
- `video*/`: مصادر كل الفيديوهات (stage.html + render.py + لقطات الشاشة + الصوت + الفيديو النهائي).
  - video3: القصير · video4: الخصوصية · video5: الشرح 4:5 · video6: تحديث QR · video7: دعوة الشيوخ · video8: الشرح الكامل 4:5 · video9: الشرح الكامل 9:16 (الشكل الجديد) · video10: النقل للتطبيق · video11: المشرف المساعد والدمج · video: الخطوط والمكتبة المشتركة
  - التشغيل: `python3 render.py <scenes> [durations]` ثم دمج out/s*.mp4 بـffmpeg concat (راجع render.py).
- `app-history/`: نسخ سابقة من index.html وسكربتات التعديل.
- `tests/`: اختبارات Playwright لكل ميزة (تشغّل على http://localhost:8765/app.html).
- `previews/`: صور معاينة.
- لا يوجد هنا أي ملف فيه أسماء أولاد حقيقية (ملفات Excel وPDF الوسامات أُرسلت ليزن بالمحادثة فقط).
