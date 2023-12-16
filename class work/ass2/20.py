# Take a list of 10 elements. Split it into middle and store the elements in two dfferent lists. 
# Example: -
# Initial list:
# 58 24 13 15 63 9 8 81 1 78
# After splitting:
# 58 24 13 15 63
#  9  8 81  1 78
lst = []
print("Enter 10 elements: ")
for i in range(0,10):
     ele = int(input(f"Enter {i+1} element : "))
     lst.append(ele)
middle_index =len(lst)//2
lst1 = lst[:middle_index]
lst2 =lst[middle_index:]

print(lst1)
print(lst2)