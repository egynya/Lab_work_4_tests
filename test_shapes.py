import unittest
import math

from circle import area as circle_area, perimeter as circle_perimeter
from rectangle import area as rect_area, perimeter as rect_perimeter
from square import area as sq_area, perimeter as sq_perimeter
from triangle import area as tri_area, perimeter as tri_perimeter


class TestGeometryLib(unittest.TestCase):
    """
    Набор unit-тестов для проверки корректности вычислений
    площади и периметра геометрических фигур.
    """

    def test_circle_area(self):
        """
        Проверяет вычисление площади круга.
        Тестируется стандартное значение (радиус 2) и граничный случай (радиус 0).
        """
        self.assertAlmostEqual(circle_area(2), 4 * math.pi)
        self.assertEqual(circle_area(0), 0)

    def test_circle_perimeter(self):
        """
        Проверяет вычисление длины окружности (периметра круга).
        Тестируется стандартное значение (радиус 2) и граничный случай (радиус 0).
        """
        self.assertAlmostEqual(circle_perimeter(2), 4 * math.pi)
        self.assertEqual(circle_perimeter(0), 0)

    def test_rectangle_area(self):
        """
        Проверяет вычисление площади прямоугольника.
        Тестируется положительные стороны и случай, когда одна из сторон 0.
        """
        self.assertAlmostEqual(rect_area(10, 5), 50)
        self.assertEqual(rect_area(10, 0), 0)

    def test_rectangle_perimeter(self):
        """
        Проверяет вычисление периметра прямоугольника.
        Тестируется стандартный набор сторон.
        """
        self.assertEqual(rect_perimeter(10, 5), 30)
        self.assertEqual(rect_perimeter(12, 21), 66)

    def test_square_area(self):
        """
        Проверяет вычисление площади квадрата.
        Тестируется стандартная сторона и граничный случай (сторона 0).
        """
        self.assertEqual(sq_area(5), 25)
        self.assertEqual(sq_area(0), 0)

    def test_square_perimeter(self):
        """
        Проверяет вычисление периметра квадрата.
        Тестируется стандартный набор сторон.
        """
        self.assertEqual(sq_perimeter(5), 20)
        self.assertEqual(sq_perimeter(6), 24)

    def test_triangle_area(self):
        """
        Проверяет вычисление площади треугольника.
        Тестируются различные значения основания и высоты.
        """
        self.assertEqual(tri_area(4, 3), 6)
        self.assertEqual(tri_area(8, 10), 40)

    def test_triangle_perimeter(self):
        """
        Проверяет вычисление периметра треугольника.
        Тестируются равносторонний и прямоугольный треугольники.
        """
        self.assertEqual(tri_perimeter(3, 4, 5), 12)
        self.assertEqual(tri_perimeter(7, 7, 7), 21)


if __name__ == "__main__":
    unittest.main()
