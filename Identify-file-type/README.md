<div dir="rtl">

# זיהוי סוג קובץ: איך מריצים

התוכנה מקבלת קובץ ומדפיסה `BMP`, `DLL`, `EXE` או `Other file`, לפי התוכן שלו ולא לפי הסיומת.

## שלב 1: מורידים
1. בעמוד הראשי של הריפו לוחצים על הכפתור הירוק **Code**, ואז **Download ZIP**.
2. לחיצה ימנית על הקובץ שירד, ואז **Extract All**.
3. בתוך התיקייה שנפתחה נמצאת התיקייה `Identify-file-type`.

## שלב 2: פותחים ב-PyCharm
1. **File**, ואז **Open**, ובוחרים את התיקייה `Identify-file-type`.
2. צריך Windows ו-Python 3. אין מה להתקין מעבר לזה.

## שלב 3: מריצים
1. פותחים את `identify_main.py`.
2. לחיצה ימנית בתוך הקובץ, ואז **Run 'identify_main'**.
3. למטה מופיע `Enter file path:`. כותבים כתובת של קובץ, למשל `example-files/myDll.ext`, ולוחצים Enter.
4. התשובה מודפסת. כדי לבדוק עוד קובץ, מריצים שוב.

## מה אמורים לראות

| כותבים | מודפס |
|---|---|
| `example-files/myBmp.ext` | `BMP` |
| `example-files/myDll.ext` | `DLL` |
| `example-files/myExe.ext` | `EXE` |
| `example-files/myPng.ext` | `Other file` |

## אם לא עובד
**מופיע `FileNotFoundError`:** הכתובת לא נכונה. לחיצה ימנית על הקובץ בסייר הקבצים, **Copy as path**, ומדביקים את הכתובת המלאה.

</div>
