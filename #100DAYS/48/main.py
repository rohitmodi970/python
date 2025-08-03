#try to avoid to change global variable in function 
x = 40#global variable
print(x)

def hello():
    y = 5
    print(y)#local variable
    x = 2
    print(x)#local variable

hello()

print(x)#global variable
#print(y)#this will cause error because  is a loccal variable and is not accessible outside of the funtion

def my_function():
    #by this we can change global variable
    global x #callin global variable
    x = 99 #global varible
    print(x)
    z = 5
    print(z)#local variable
my_function()
print(x)#global variable