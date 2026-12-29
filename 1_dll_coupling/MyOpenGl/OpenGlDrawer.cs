using System;
using Geometry;
using Interfaces;

namespace MyOpenGl
{
    // לא מציירים באמת, רק מדפיסים מה היינו מציירים
    public class OpenGlDrawer : IDrawer
    {
        public void DrawCircle(Circle circle)
        {
            Console.WriteLine("OpenGl: circle, radius " + circle.Radius);
        }

        public void DrawRectangle(Rectangle rectangle)
        {
            Console.WriteLine("OpenGl: rectangle, " + rectangle.Width + " x " + rectangle.Height);
        }

        public void DrawTriangle(Triangle triangle)
        {
            Console.WriteLine("OpenGl: triangle, base " + triangle.Base + ", height " + triangle.Height);
        }
    }
}
