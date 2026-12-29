namespace Geometry
{
    // כל צורה גיאומטרית חייבת להיות מסוג IGeometry
    public interface IGeometry { }

    public class Circle : IGeometry { public int Radius; }

    public class Rectangle : IGeometry { public int Width, Height; }

    public class Triangle : IGeometry { public int Base, Height; }
}
