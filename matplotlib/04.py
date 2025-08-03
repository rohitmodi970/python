# n = int(input())
# a = list(map(int, input().split()))

# if not a:  # Check if the list is empty
#     print("Empty list")
# elif a[0] == 0:
#     print(0)
# else:
#     ans = 0
#     key = 1
#     i = 0
#     while i < n:
#         if a[i] == key:
#             ans += 1
#             key = key^1
#         i += 1
#     print(ans)
l = [1,1,0,0,0,1,0]
C=0
if(l[0]==0):
    print("Closed")
else:
    for i in range(len(l)):
        if(l[i]==1):
            C+=1
            for j in range (len(l)):
                if(l[j]==1):
                    l[j]=0
                elif(l[j]==0):
                    l[j]=1
        
print("No.of prisoners released:",C)