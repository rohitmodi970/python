# Create a program that determines and displays the number of unique characters in a string entered by 
# the user. For example, hello, World! has 10 unique characters while zzz has only one unique 
# character.
def remove(lst):
     final_lst = []
     for num in lst:
          if num not in final_lst:
               final_lst.append(num)
     return final_lst
def Remove2(lst2):
    return list(set(lst2))


n = input("Enter string: ")
print(f"String entered by the user:{n}")
fi=remove(n)
fi2 = Remove2(n)
print("by not using inbuilt function")
print(len(fi))
print("by using inbuilt function")
print(len(fi2))