class Rectangle:
    def __init__(self, width, height):
        self.width=width
        self.height=height
    def area(self):
        return self.width * self.height
    def perimetr(self):
        return self.width*2+self.height*2
    def __eq__(self, other):
        return self.area==other.area
    def __it__(self, other):
        return self.area()>other.area()

    def __add__(self,other):
        if self.width==other.width:
            Rectangle(self.width, self.height+other.height)
        else:
            return ValueError
    def __repr__(self):
        return f"Rectangle({self.width},{self.height})"
    def __str__(self):
        return f"Прямоугольник {self.width}*{self.height}"
rectangle1=Rectangle(4, 2)
rectangle2=Rectangle(3,7)
print(rectangle1.__str__())
print(rectangle1.__add__(rectangle2))