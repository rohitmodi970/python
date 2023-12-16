#basic exception handling
a= input("Enter the number: ")
print(f"Multiplicatin Table of {a} is : ")
try:
     for i in range(1,11):
          print(f"{int(a)} X {i} = {int(a) * i}")
except Exception as e:
     print(e)

print("Some imp lines of code")
print("End of program")

a= input("Enter the number: ")
print("Multiplicatin Table of {a} is : ")
try:
     for i in range(1,11):
          print(f"{int(a)} X {i} = {int(a) * i}")
except:
     print("Invalid Input")

print("Some imp lines of code")
print("End of program")
#for specific error
try:
     num = int(input("Enter an integer: "))
     a = [6,3]
     print(a[num])
except ValueError:
     print("Number Entered is not an integer.")

except IndexError:
     print("Index Error")
