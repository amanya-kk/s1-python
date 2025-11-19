square_area=lambda side:side*side
rectangle_area=lambda length,width:length*width
triangle_area=lambda base,height:0.5*base*height

side=float(input("enter the side of square:"))
length=float(input("enter the length of square:"))
width=float(input("enter the width of square:"))
base=float(input("enter the base of square:"))
height=float(input("enter the height of square:"))

print("Area of square:",square_area(side))
print("Area of rectangle:",rectangle_area(length,width))
print("Area of square:",triangle_area(base,height))