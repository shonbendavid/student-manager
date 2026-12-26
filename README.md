מערכת לניהול תלמידים ומטלות

מערכת ווב פשוטה לניהול תלמידים, מטלות וציונים עבור מורים.

קישור למערכת

• כתובת האתר: [הדבק כאן את הקישור מ-Render]
• שים לב: האתר מתארח בשרת חינמי של Render, ולכן הטעינה הראשונה עלולה לקחת כ-30 שניות.

פרטי התחברות לבדיקה

• שם: ישראל ישראלי
• תעודת זהות: 123456789

טכנולוגיות

• Python + Flask: ניהול צד השרת והניתוב (Routing).
• SQLAlchemy: עבודה מול מסד הנתונים (ORM).
• PostgreSQL (Neon): מסד נתונים מרוחק לשמירה קבועה של הנתונים.
• HTML, Jinja2, Bootstrap 5 (RTL): ממשק משתמש רספונסיבי מותאם לעברית.
• Render + Gunicorn: אחסון והרצת השרת בסביבת ייצור.

הפעלה מקומית

1. שכפול הפרויקט וכניסה לתיקייה:bash
git clone <repo-url>
cd student-manager
השתמש בקוד בזהירות.
2. יצירה והפעלה של סביבה וירטואלית:bash
python -m venv venv
venv\Scripts\activate
השתמש בקוד בזהירות.
(ב-Linux/Mac יש להריץ source venv/bin/activate)
3. התקנת תלויות:bash
pip install -r requirements.txt
השתמש בקוד בזהירות.
4. יצירת קובץ .env בתיקייה הראשית (לפי .env.example) והגדרת המשתנים:env
DATABASE_URL="your_postgresql_url"
SECRET_KEY="random_secret_key"
השתמש בקוד בזהירות.
5. הרצת האפליקציה:bash
python app.py
השתמש בקוד בזהירות.
לאחר מכן יש לגשת לכתובת http://127.0.0.1:5000.