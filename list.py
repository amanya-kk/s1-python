num=[-1,-3,-6,0,5,6]
pos_num=[ n for n in num if n>0]
print(pos_num)
#sqaures
N=10
squares=[x**2 for x in range(1,N+1)]
print(squares)
#vowels
w=input('enter a word')
v=[ i for i in w if i.lower() in "aeiou"]
print("vowels in this word:",v)
#ordinals
word=input("enter a word")
ordinals=[ord(ch)for ch in word]
print("ordinal values:",ordinals)


