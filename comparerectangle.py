class  Rectangle:
  def __init__(self,length,breadth):
     self.length=length
     self.breadth=breadth
  def area(self):
     return self.length*self.breadth
  def perimeter(self):
     return 2*(self.length* self.breadth)
l1=int(input("enter the length 1:"))
b1=int(input("enter the breadth 1:"))
r1=Rectangle(l1,b1)
print("Area of Rectangle l:",r1.area())
print("Perimeter of rectangle l:",r1.perimeter())
l2=int(input("enter the length2:"))
b2=int(input("enter the breadth 2:"))
r2=Rectangle(l2,b2)
print("area of rectangle 2:",r2.area())
print("perimeter of rectangle 2:",r2.perimeter())
a1=r1.area()
a2=r2.area()
if a1>a2:
        print("Area of rectangle 1is higher")
elif a1==a2:
        print("Areas are equal")
else:
        print("Area of rectangle 2 is higher")

