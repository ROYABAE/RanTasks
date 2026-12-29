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

            // עוברים על כל המחלקות שיש ב-DLL
            foreach (Type type in dll.GetTypes())
            {
                // האם המחלקה הזו מממשת את IDrawer?
                if (typeof(IDrawer).IsAssignableFrom(type))
                {
                    // כמו new, רק שאת סוג המחלקה גילינו עכשיו
                    return (IDrawer)Activator.CreateInstance(type);
                }
            }

            throw new Exception("No drawer was found in " + dllPath);
        }
    }
}
