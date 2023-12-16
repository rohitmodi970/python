# . Write a program to check whether a given element is present in the list or not (in 2 ways: 1) by using inbuilt function 2) by not using inbuilt function).
def check(lst1, element):
    for i in lst1:
        if i == element:
            return 1
    return 0

def check2(lst, element):
    n = lst.count(element)
    if n >= 1:
        print(f"The element {element} is present in the list.")
    else:
        print(f"The element {element} is not present in the list.")

lst = [4, 5, 6, 4, 2, 3, 9, 7, 5, 5, 2, 1, 'Harry']

print("By not using inbuilt function")
print(lst)
print("Checking if 'Harry' is present or not using check():", check(lst, 'Harry'))

print("\nBy using inbuilt function")
print(lst)
check2(lst, 'Harry')
