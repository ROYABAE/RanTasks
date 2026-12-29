using System;
using Geometry;
using Interfaces;

namespace MyUnity3D
{
    // לא מציירים באמת, רק מדפיסים מה היינו מציירים
    public class UnityDrawer : IDrawer
    {
        public void DrawCircle(Circle c) { Console.WriteLine("Unity: circle, radius " + c.Radius); }

        public void DrawRectangle(Rectangle r) { Console.WriteLine("Unity: rectangle, " + r.Width + " x " + r.Height); }

        public void DrawTriangle(Triangle t) { Console.WriteLine("Unity: triangle, base " + t.Base + ", height " + t.Height); }
    }
}
