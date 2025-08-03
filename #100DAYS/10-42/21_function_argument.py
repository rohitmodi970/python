#Required argument
def average (a,b):
    print("The average is ",(a+b)/2)

average(4,6)

# Default argument
def average (a=6,b=9):
    print("The average is ",(a+b)/2)

average() 

# 2 Default argument
def average (a=6,b=9):
    print("The average is ",(a+b)/2)

average(3) # a=3 and b by default

# 3 Default argument
def average (a=6,b=9):
    print("The average is ",(a+b)/2)

average(b=3) # a by default i.e a=6

# 3 Default argument
def average (a=6,b=9):
    print("The average is ",(a+b)/2)

average(4,8) # a=4,b=8 default value not taken

# 3 Default argument
def average (a=6,b=9):
    print("The average is ",(a+b)/2)

average(b = 12,a = 8) 

def name (fname ,mname = "jhon" ,lname = "Whatson"):
    print("Hello,",fname ,mname,lname)

name("Amy")
name("Amy","Agarwal")
name("Amy","Agarwal","Jain")

# variable length argument
def average(*numbers):
    # print(type(numbers))
    sum=0
    for i in numbers:
        sum = sum + i
    print("Average is : ",sum/len(numbers))

average(5,6,7,8,6,2,1,4,5,3,)# we can take multiple value

#reurn
def average(*numbers):
#     print(type(numbers))
    sum=0
    for i in numbers:
        sum = sum + i
    return sum/len(numbers)

c=average(5,6,7,8,5,3,)
print("Average is : ",c)