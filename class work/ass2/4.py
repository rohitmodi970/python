# Write a program to remove the duplicate elements in a list (in 2 ways: 1) by using inbuilt function 2) by not using inbuilt function).
def remove(lst):
     final_lst = []
     for num in lst:
          if num not in final_lst:
               final_lst.append(num)
     return final_lst

duplicate = [1,2,5,2,6,1,2,3,3,4,2,9,'Harry','Harry','RKM']
print(duplicate)
print("by not using inbuilt function")
print(remove(duplicate))


def Remove2(lst2):
    return list(set(lst2))
print("by using inbuilt function")


print(Remove2(duplicate))#et(duplicate) part converts the list to a set, removing duplicates in the process, and list() then converts it back to a list.
