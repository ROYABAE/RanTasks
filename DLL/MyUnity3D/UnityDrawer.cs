using System;
using Geometry;
using Interfaces;

namespace MyUnity3D
{
    // לא מציירים באמת, רק מדפיסים מה היינו מציירים
    public class UnityDrawer : IDrawer
    {
        public void DrawCircle(Circle circle)
        {
            Console.WriteLine("Unity: circle, radius " + circle.Radius);
        }

        public void DrawRectangle(Rectangle rectangle)
        {
            Console.WriteLine("Unity: rectangle, " + rectangle.Width + " x " + rectangle.Height);
        }

        public void DrawTriangle(Triangle triangle)
        {
            Console.WriteLine("Unity: triangle, base " + triangle.Base + ", height " + triangle.Height);
        }
    }
}
