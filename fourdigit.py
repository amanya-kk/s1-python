start=int(input("enter the starting number of range:"))
end=int(input("enter the ending number of range:"))
print("four digit number with all even digit and perfect squares:")
for num in range(start,end+1):
    root=int(num**0.5)
    if root*root==num:
        digits=str(num)
        if all (int(d)%2==0for d in digits):
            print(num)