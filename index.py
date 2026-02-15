a=input("enter your age: ")
b=input("input an even number: :")
c=input("input an odd number: ")

temp=a
a=c
c=temp
temp=b
b=c
c=temp

print("value of a after swapping is",a)
print("value of b after swapping is",b)
print("value of c after swapping is",c) 
