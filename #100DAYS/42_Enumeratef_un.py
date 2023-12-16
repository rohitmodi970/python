marks = [12,56,32,99,12,45,3,9,95]
#method-1 without using enumerate function
# index = 0
# for mark in marks:
#      print(mark)
#      if(index==3):
#           print("RKM, awesomee!")
#      index +=1

#method-2nd  using enumerate function

# for index,mark in enumerate(marks):
#      print(mark)
#      if(index==3):
#           print("RKM, awesomee!")
#method 3 -using enumerate function by initializing index=1
for index,mark in enumerate(marks,start =1):
     print(mark)
     if(index==3):
          print("RKM, awesomee!")

fruits = ['apple','banana','mango']
for num ,fruit in enumerate(fruits):
     print(f"{num+1}: {fruit}")