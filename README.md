# משימות רן

**הורדה:** כפתור Code הירוק ← Download ZIP ← לחלץ את הקובץ (Extract All) ← לפתוח את התיקייה של המשימה.

צריך Windows ו-Python 3. אין מה להתקין מעבר לזה, כל הספריות מגיעות עם פייתון. למשימת DLL צריך Visual Studio.

## MultiClientChat - צ'אט מרובה משתמשים
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `server.py`.
3. מריצים את `client.py` כמה פעמים, פעם לכל משתמש, וכותבים שם.
   ב-PyCharm צריך לסמן קודם: Edit Configurations ← Modify options ← Allow multiple instances.

## Registry - שרת ולקוח עם registry
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `server.py`.
3. מריצים את `client.py`. בפעם הראשונה הוא שואל: IP הוא `127.0.0.1` ו-PORT הוא `5000`. בפעם הבאה הוא כבר זוכר.

השרת של הצ'אט והשרת של ה-registry משתמשים באותו פורט, אז לא מריצים את שניהם יחד.

## SecureDB - דאטא בייס thread safe
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `test_secure_db.py`.

הנתונים נשמרים בקובץ `ran.pkl`. כדי להתחיל מחדש, מוחקים אותו.

## IdentifyFileType - זיהוי סוג קובץ
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `main.py` וכותבים נתיב לקובץ, למשל `C:\Windows\System32\notepad.exe`.

## DLL - טעינת ספרייה עם reflection
1. פותחים את `AchlaProj.sln` ב-Visual Studio.
2. לוחצים Start.
3. כדי להחליף ספרייה, כותבים `MyOpenGl` או `MyUnity3D` בקובץ `AchlaProj/library.txt` ומריצים שוב.
