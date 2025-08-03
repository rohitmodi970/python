# do while loop is not available in python but
# we can create a do while loop in python by
# the use of an infinite while loop with a break statement 
# wrapped  in an if statement that checks a given 
# condition and break the iteration if that condition 
# becomes true

#example
while True :
    number = int(input("Enter a positive number : "))
    print(number)
    if not number >0:
        break