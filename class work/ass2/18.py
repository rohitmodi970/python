# Make a list by taking 10 inputs from user. Now delete all repeated elements of the list.
# Example: - INPUT: [1,2,3,2,1,3,12,12,32,32] OUTPUT: [1,2,3,12,32]
def dup(lst2):
    return list(set(lst2))
lst = []
for i in range(0,10):
     ele = int(input(f"Enter {i+1} element : "))
     lst.append(ele)
print(f"INPUT{lst}")
n = dup(lst)
n.sort()
print(f"OUTPUT: {n}")