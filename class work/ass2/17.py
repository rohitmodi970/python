# Write a program that compute the second largest element of the list.
lst = [4,5,6,1,2,3,9,8,7,11,13]
print(lst)
lst.sort()
n = len(lst)

print(f"the second largest element of the list : {lst[n-2]}") #this code has time complexity of O(nlog(n))
#method 2nd

max_element = max(lst[0], lst[1])
second_max = min(lst[0], lst[1])

for i in range(2, len(lst)):
    if lst[i] > max_element:
        second_max = max_element
        max_element = lst[i]
    elif lst[i] > second_max and lst[i] != max_element:
        second_max = lst[i]

print(f"The second largest element of the list: {second_max}")
