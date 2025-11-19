num=int(input("enter a number:"))
fact=1
if num<0:
    print("sorry,factorial does not exit for negative numbers")
elif num==0:
 print("the factorial of is 1")
else:
 for i in range(1,num+1):
    fact=fact*i
    print("the factorial of",num,"is",fact)