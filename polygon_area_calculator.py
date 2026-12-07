class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** 0.5

    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return "Too big for picture."
        lines = ["*" * self.width for _ in range(self.height)]
        return "\n".join(lines) + "\n"

    def get_amount_inside(self, shape):
        return (self.width // shape.width) * (self.height // shape.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_side(self, side):
        self.width = side
        self.height = side

    def set_width(self, side):
        self.set_side(side)

    def set_height(self, side):
        self.set_side(side)

    def __str__(self):
        return f"Square(side={self.width})"

if __name__ == "__main__":
    rect = Rectangle(10, 5)
    print(rect.get_area())        # 50
    print(rect.get_perimeter())   # 30
    print(rect.get_diagonal())    # 11.180339887498949
    print(rect)                   # Rectangle(width=10, height=5)
    print(rect.get_picture())

    sq = Square(9)
    print(sq)                     # Square(side=9)
    print(sq.get_area())          # 81

    sq.set_width(4)
    print(sq)                     # Square(side=4)

    small = Rectangle(5, 5)
    print(rect.get_amount_inside(small))  # 2