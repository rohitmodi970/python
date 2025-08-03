marks = [8,9,7,"Harry",True,98,78,56,54,5,67]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(marks[2])
# print(marks[3])
# print(marks[4])

# print(marks[-3])# Negative Index
# print(marks[len(marks)-3])# Positive Index
# print(marks[5-3])# Positive Index
# print(marks[2])# Positive Index

# if 7 in marks:
#      print("Yes")
# else:
#      print("No")

# if "Harry" in marks:
#      print("Yes")
# else:
#      print("No")

# if "7" in marks:
#      print("Yes")
# else:
#      print("No")

# # same thing applies for strings
# if "arry" in "Harry":
#      print("Yes")
# else:
#      print("No")

# print(marks)
# print(marks[:])# Python automatically takes [0:len(marks)]
# print(marks[0:8])
# print(marks[0:8:2])


#list comprehension
lst = [i*i for i in range(10)]
print(lst)
lst = [i*i for i in range(10) if i%2 ==0]
print(lst)