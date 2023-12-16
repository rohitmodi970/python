# Write a program to reverse a list (in 2 ways: 1) by using inbuilt function 2) by not using inbuilt function).
print("Case-I : By using inbuilt function reverse")
lst = [3,2,4,5,6,7,8,9]
print("Before reverse",lst)
lst.reverse()
print("By using inbuilt function reverse",lst)

print("Case-II : By not using inbuilt function")
print("mEthod -1")
lst2 = [1,2,3,4,5,6,7,8,9,'Hello']
print("Before reverse",lst2)
n = len(lst2)
lst1 = []
for i in range(n-1,-1,-1):
     lst1.append(lst2[i])
print('By not using inbuilt function: ',lst1)

print("Method -2")
reversed_lst = lst2[::-1]
print('By not using inbuilt function: ',reversed_lst)