# Write a program to find the maximum and minimum element in a list (in 2 ways: 1) by using inbuilt function 2) by not using inbuilt function)
def min_max1(lst) :
     print(lst)
     a= min(lst)
     b = max(lst)
     print("Minimum element in a list : ",a)
     print("Maximum element in a list : ",b)

def min_max2(lst) :
     print(lst)
     mini = lst[0]
     maxi = lst[0]
     for i in range(0,len(lst)):
          if mini > lst[i]:
               mini =  lst[i]
          if maxi < lst[i]:
               maxi = lst[i]
     print("Minimum element in a list : ",mini)
     print("Maximum element in a list : ",maxi)

num  = [5,6,7,8,4,9,15,2,8,2,22,4]
print("By using inbuilt function")
min_max1(num)

print("By not using inbuilt function")
min_max2(num)