using System;
using Geometry;
using Interfaces;

namespace MyOpenGl
{
    // לא מציירים באמת, רק מדפיסים מה היינו מציירים
    public class OpenGlDrawer : IDrawer
    {
        public void DrawCircle(Circle c) { Console.WriteLine("OpenGl: circle, radius " + c.Radius); }

        public void DrawRectangle(Rectangle r) { Console.WriteLine("OpenGl: rectangle, " + r.Width + " x " + r.Height); }

        public void DrawTriangle(Triangle t) { Console.WriteLine("OpenGl: triangle, base " + t.Base + ", height " + t.Height); }
    }
}
