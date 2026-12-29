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
            // התיקייה שבה נמצאת התוכנה
            string folder = AppDomain.CurrentDomain.BaseDirectory;

            // בקובץ library.txt כתוב איזו ספרייה מותקנת: MyOpenGl או MyUnity3D
            string libraryName = File.ReadAllText(Path.Combine(folder, "library.txt")).Trim();
            string dllPath = Path.Combine(folder, libraryName + ".dll");

            // התוכנה לא יודעת איזו ספרייה קיבלה. היא רק יודעת שזה IDrawer.
            IDrawer drawer = Loader.Load(dllPath);

            Circle circle = new Circle();
            circle.Radius = 5;
            drawer.DrawCircle(circle);

            Rectangle rectangle = new Rectangle();
            rectangle.Width = 4;
            rectangle.Height = 3;
            drawer.DrawRectangle(rectangle);

            Triangle triangle = new Triangle();
            triangle.Base = 6;
            triangle.Height = 2;
            drawer.DrawTriangle(triangle);

            // מדפיסים את כל ה-DLL שנטענו, כדי לוודא שנטענה רק הספרייה הנכונה
            Console.WriteLine();
            Console.WriteLine("Loaded libraries:");
            foreach (Assembly assembly in AppDomain.CurrentDomain.GetAssemblies())
            {
                Console.WriteLine(assembly.GetName().Name);
            }

            Console.WriteLine("Press Enter to exit");
            Console.ReadLine();
        }
    }
}
