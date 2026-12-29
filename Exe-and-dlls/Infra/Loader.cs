using System;
using System.Reflection;
using Interfaces;

namespace Infra
{
    public class Loader
    {
        // מקבלת נתיב לקובץ DLL, ומחזירה את ה-Drawer שנמצא בתוכו
        public static IDrawer Load(string dllPath)
        {
            // טוענים את ה-DLL בזמן שהתוכנה כבר רצה. זה ה-reflection.
            Assembly dll = Assembly.LoadFrom(dllPath);

            // מחפשים ב-DLL מחלקה שמממשת את IDrawer, ויוצרים ממנה אובייקט
            foreach (Type type in dll.GetTypes())
                if (typeof(IDrawer).IsAssignableFrom(type))
                    return (IDrawer)Activator.CreateInstance(type);

            throw new Exception("No drawer was found in " + dllPath);
        }
    }
}
