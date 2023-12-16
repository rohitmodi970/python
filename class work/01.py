# Write a program to find out the Addition of two numbers, swap two numbers using third 
# variable and without using third variable.
#1
a = int(input("Enter 1st no. : "))
b = int(input("Enter 2nd no. : "))
print('\nAddition of two numbers is ',a+b)
#2
print("\nBefore swapping(using third variable) a =", a, "and b =", b)
temp = a
a =b
b = temp
print("After swapping(using third variable) a =", a, "and b =", b)
#3
print("\nBefore swapping(without using third variable) a =", a, "and b =", b)
a=a+b
b=a-b
a=a-b
print("After swapping(using third variable) a =", a, "and b =", b)