using System;
using System.IO;
using System.Reflection;
using Geometry;
using Infra;
using Interfaces;

namespace AchlaProj
{
    class Program
    {
        static void Main()
        {
            // בקובץ library.txt כתוב איזו ספרייה מותקנת: MyOpenGl או MyUnity3D
            string folder = AppDomain.CurrentDomain.BaseDirectory;
            string libraryName = File.ReadAllText(folder + "library.txt").Trim();

            // התוכנה לא יודעת איזו ספרייה קיבלה. היא רק יודעת שזה IDrawer.
            IDrawer drawer = Loader.Load(folder + libraryName + ".dll");
            drawer.DrawCircle(new Circle { Radius = 5 });
            drawer.DrawRectangle(new Rectangle { Width = 4, Height = 3 });
            drawer.DrawTriangle(new Triangle { Base = 6, Height = 2 });

            // מדפיסים את כל ה-DLL שנטענו, כדי לוודא שנטענה רק הספרייה הנכונה
            Console.WriteLine("\nLoaded libraries:");
            foreach (Assembly assembly in AppDomain.CurrentDomain.GetAssemblies())
                Console.WriteLine(assembly.GetName().Name);

            Console.WriteLine("Press Enter to exit");
            Console.ReadLine();
        }
    }
}
