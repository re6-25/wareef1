# منصة وريف (Wareef Platform)

منصة تفاعلية متكاملة لإدارة الدورات التدريبية، المشاريع، والحقائب التدريبية. تم تطويرها باستخدام إطار عمل **Django** لتقديم تجربة مستخدم سلسة وإدارة متطورة للمحتوى.

---

## 🌟 الميزات الرئيسية (Features)
- **إدارة الحسابات (Accounts):** نظام تسجيل دخول وتسجيل مستخدمين آمن ومتكامل.
- **الدورات التدريبية (Courses):** عرض وإدارة الدورات التعليمية وتصنيفاتها.
- **المشاريع (Projects):** قسم مخصص لمتابعة المشاريع وإدارتها.
- **الحقائب التدريبية (Kits):** توفير موارد وحقائب تدريبية للمستخدمين.
- **التقييمات والمراجعات (Reviews):** نظام تقييم متكامل للخدمات والمحتوى.
- **الإشعارات (Notifications):** نظام تنبيهات فوري لتبقيك على اطلاع بآخر المستجدات.
- **لوحة تحكم (Admin Panel):** واجهة إدارة متطورة باستخدام `django-jazzmin` لإدارة المنصة بالكامل.

---

## 📸 لقطات من واجهة المنصة (Screenshots)

إليك بعض الواجهات الخاصة بالموقع:

<div align="center">
  <img src="wareef-pic/Screenshot%202026-06-10%20233647.png" alt="الواجهة الرئيسية" width="80%">
  <br><em>الواجهة الرئيسية</em><br><br>
  
  <img src="wareef-pic/Screenshot%202026-06-10%20233656.png" alt="واجهة 1" width="80%">
  <br><em>تفاصيل المنصة 1</em><br><br>

  <img src="wareef-pic/Screenshot%202026-06-10%20233715.png" alt="واجهة 2" width="80%">
  <br><em>تفاصيل المنصة 2</em><br><br>

  <img src="wareef-pic/Screenshot%202026-06-10%20233725.png" alt="واجهة 3" width="80%">
  <br><em>لوحة الإدارة / الأقسام الداخلية 1</em><br><br>

  <img src="wareef-pic/Screenshot%202026-06-10%20233731.png" alt="واجهة 4" width="80%">
  <br><em>لوحة الإدارة / الأقسام الداخلية 2</em><br><br>

  <img src="wareef-pic/Screenshot%202026-06-10%20233736.png" alt="واجهة 5" width="80%">
  <br><em>واجهة 5</em><br><br>

  <img src="wareef-pic/Screenshot%202026-06-10%20233744.png" alt="واجهة 6" width="80%">
  <br><em>واجهة 6</em><br>
</div>

---

## 🛠️ التقنيات المستخدمة (Tech Stack)
- **Backend:** Python, Django 5.x
- **Frontend:** HTML, CSS, JavaScript (مع مكتبات الواجهة الأمامية)
- **Database:** SQLite (قابل للتحويل إلى PostgreSQL أو MySQL)
- **Admin Panel:** Django-Jazzmin

---

## 🚀 كيفية تشغيل المشروع محلياً (Local Setup)

1. **استنساخ المستودع (Clone Repository):**
   ```bash
   git clone https://github.com/your-username/wareef.git
   cd wareef
   ```

2. **إنشاء وتفعيل البيئة الوهمية (Virtual Environment):**
   ```bash
   python -m venv venv
   # لنظام الويندوز:
   .\venv\Scripts\activate
   # لنظام الماك/لينكس:
   source venv/bin/activate
   ```

3. **تثبيت المتطلبات (Install Dependencies):**
   ```bash
   cd wareef
   pip install -r requirements.txt
   ```

4. **تطبيق قواعد البيانات (Migrations):**
   ```bash
   python manage.py migrate
   ```

5. **إنشاء حساب مشرف (Superuser) (اختياري):**
   ```bash
   python manage.py createsuperuser
   ```

6. **تشغيل السيرفر (Run Server):**
   ```bash
   python manage.py runserver
   ```
   *انتقل إلى `http://127.0.0.1:8000/` لاستعراض الموقع.*

---
**حقوق النشر © 2026 Wareef Academy.**
**تم التطوير بواسطة: المهندسة ريم طاهر محمد الوعيل**
