using Geometry;

namespace Interfaces
{
    // "חוזה": כל ספרייה גרפית חייבת לדעת לעשות את שלוש הפעולות האלה
    public interface IDrawer
    {
        void DrawCircle(Circle circle);
        void DrawRectangle(Rectangle rectangle);
        void DrawTriangle(Triangle triangle);
    }
}
