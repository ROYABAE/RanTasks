# משימות רן

**הורדה:** כפתור Code הירוק ← Download ZIP ← לחלץ את הקובץ (Extract All) ← לפתוח את התיקייה של המשימה.

צריך Windows ו-Python 3. אין מה להתקין מעבר לזה, כל הספריות מגיעות עם פייתון. למשימה Exe-and-dlls צריך Visual Studio.

## איזו תיקייה שייכת לאיזו מטלה

| תיקייה | שם המטלה בקלאסרום | מה מריצים |
| --- | --- | --- |
| `Exe-and-dlls` | Exe and dlls | `AchlaProj.sln` |
| `Registry-client-server` | תרגיל registry עם client server | `registry_server.py` ואז `registry_client.py` |
| `Identify-file-type` | identify file type | `identify_main.py` |
| `Multi-client-chat` | 2. צ'אט מרובה משתמשים | `chat_server.py` ואז `chat_client.py` |
| `Thread-safe-DB` | 2 Thread Safe DB | `test_secure_db.py` |

## Multi-client-chat
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `chat_server.py`.
3. מריצים את `chat_client.py` כמה פעמים, פעם לכל משתמש, וכותבים שם.
   ב-PyCharm צריך לסמן קודם: Edit Configurations ← Modify options ← Allow multiple instances.

## Registry-client-server
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `registry_server.py`.
3. מריצים את `registry_client.py`. בפעם הראשונה הוא שואל: IP הוא `127.0.0.1` ו-PORT הוא `5000`. בפעם הבאה הוא כבר זוכר.

השרת של הצ'אט והשרת של ה-registry משתמשים באותו פורט, אז לא מריצים את שניהם יחד.

## Thread-safe-DB
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `test_secure_db.py`.

הנתונים נשמרים בקובץ `ran.pkl`. כדי להתחיל מחדש, מוחקים אותו.

## Identify-file-type
1. פותחים את התיקייה ב-PyCharm.
2. מריצים את `identify_main.py` וכותבים נתיב לקובץ, למשל `C:\Windows\System32\notepad.exe`.

## Exe-and-dlls
1. פותחים את `AchlaProj.sln` ב-Visual Studio.
2. לוחצים Start.
3. כדי להחליף ספרייה, כותבים `MyOpenGl` או `MyUnity3D` בקובץ `AchlaProj/library.txt` ומריצים שוב.
