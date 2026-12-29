<div dir="rtl">

# Exe and dlls: איך מריצים

תוכנה שמציירת צורות (מדפיסה למסך), וטוענת בזמן ריצה רק ספריית ציור אחת: `MyOpenGl` או `MyUnity3D`.

## שלב 1: מורידים
1. בעמוד הראשי של הריפו לוחצים על הכפתור הירוק **Code**, ואז **Download ZIP**.
2. לחיצה ימנית על הקובץ שירד, ואז **Extract All**.
3. בתוך התיקייה שנפתחה נמצאת התיקייה `Exe-and-dlls`.

## שלב 2: פותחים ב-Visual Studio
1. צריך Visual Studio (לא VS Code) עם **.NET desktop development**.
2. בתוך `Exe-and-dlls`, לחיצה כפולה על `AchlaProj.sln`.
3. אם מופיעה שאלה אם לסמוך על הפרויקט, מאשרים.

## שלב 3: מריצים
1. בצד, ב-Solution Explorer, השם `AchlaProj` צריך להיות מודגש. אם לא: לחיצה ימנית עליו, ואז **Set as Startup Project**.
2. לוחצים **F5**.

## מה אמורים לראות
```
OpenGl: circle, radius 5
OpenGl: rectangle, 4 x 3
OpenGl: triangle, base 6, height 2
```

אחר כך מודפסת רשימת הספריות שנטענו. `MyOpenGl` נמצאת בה, ו-`MyUnity3D` לא. לוחצים Enter כדי לסגור.

## שלב 4: מחליפים ספרייה
1. בתוך הפרויקט `AchlaProj` פותחים את `library.txt`.
2. מוחקים את `MyOpenGl`, כותבים `MyUnity3D`, ושומרים.
3. לוחצים שוב **F5**.

עכשיו מודפס `Unity` במקום `OpenGl`, וברשימה מופיעה רק `MyUnity3D`. לא שינינו אף שורת קוד.

## אם לא עובד
- **שגיאה על .NET Framework 4.7.2:** פותחים את Visual Studio Installer, לוחצים **Modify**, ומסמנים **.NET desktop development**.
- **שגיאה שקובץ DLL לא נמצא:** בודקים שהשם ב-`library.txt` כתוב נכון, ואז **Build**, ואז **Rebuild Solution**.

</div>
