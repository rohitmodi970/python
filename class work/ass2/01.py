# Write a program to create a user defined list

# creating an empty list
lst = []

n = int(input("Enter number of elements : "))

for i in range(0,n):
     ele = input("Enter element : ")
     lst.append(ele)
print(lst)