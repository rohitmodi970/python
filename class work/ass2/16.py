# Write a program that computes the length of a given list or string. (in 2 ways: 1) by using inbuilt function 2) by not using inbuilt function)
def method2(lis):
     n2 = 0
     for i in lis:
          n2 +=1
     return n2
print("Method-1")
lst = [4,5,6,1,2,3,4,7,9,4,4,'RKM']
num = 'how are you'
n1 = len(num)
print(f"the length of a given list by using inbuilt function : {n1}")


print("\nMethod-2")
print(f"the length of a given list by not using inbuilt function : {method2(num)}")
