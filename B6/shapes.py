from abc import ABC, abstractmethod
import math

# TRỪU TƯỢNG
class Shape(ABC):
    def __init__(self, size):
        # ĐÓNG GÓI
        if size <= 0:
            raise ValueError("Kich thuoc phai lon hon 0")
        self._size = size

    @property
    def size(self):
        return self._size

    @abstractmethod
    def area(self):
        pass

# KẾ THỪA
class Square(Shape):
    def __init__(self, side):
        super().__init__(side)

    def area(self):
        return self.size * self.size


class Circle(Shape):
    def __init__(self, radius):
        super().__init__(radius)

    def area(self):
        return math.pi * (self.size ** 2)

def total_area(shapes):
    total = 0
    for shape in shapes:
        # ĐA HÌNH
        total += shape.area()
    return total

if __name__ == "__main__":
    sq = Square(3)
    ci = Circle(2)

    print("Square(3).size =", sq.size)
    print("Square(3).area() =", sq.area())
    print(f"Circle(2).area() = {ci.area():.2f}")
    print(f"total_area([Square(3), Circle(2)]) = {total_area([sq, ci]):.2f}")
    print("total_area([]) =", total_area([]))

    try:
        Circle(0)
    except ValueError as e:
        print("Circle(0) -> ValueError:", e)

    try:
        Square(-1)
    except ValueError as e:
        print("Square(-1) -> ValueError:", e)

    try:
        Shape(3)
    except TypeError as e:
        print("Shape(3) -> TypeError:", e)