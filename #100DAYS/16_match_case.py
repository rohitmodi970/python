x= int(input("Enter the value of x: "))
#x is the variable to match
match x:
    # if x is 0
    case 0:
        print("x is zero")
     # case with if-condition
    case 5:
        print("Case x is",x)
    # default case with condition
    case _ if x!=90:
        print("Case x is not 90 ")
    case _ if x!=80:
        print("Case x is not 80")
  # default case withot condition
  # so it is basically just an else
    case _ :
        print("Case x is :",x)