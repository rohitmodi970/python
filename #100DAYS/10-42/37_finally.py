try:
     l = [1,3,5,6,7]
     i = int(input("Enter the index: "))
     print(l[i])
except:
     print("Some error occured")
finally:
     print("I am always executed")#it will always executed
def func1():
     try:
          l = [1,3,5,6,7]
          i = int(input("Enter the index: "))
          print(l[i])
          return 1
     except:
          print("Some error occured")
          return 0
     finally:
          print("I am always executed")#it will always executed even function returned before ,yea jarruatt hai finally ka
     
x= func1()
print(x)

def func1():
     try:
          l = [1,3,5,6,7]
          i = int(input("Enter the index: "))
          print(l[i])
          return 1
     except:
          print("Some error occured")
          return 0
     
     print("I am always executed")#it will not always executed even function returned before
     
x= func1()
print(x)