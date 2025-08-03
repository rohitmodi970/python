# variable length argument
def average(*numbers):
    # print(type(numbers))
    sum=0
    for i in numbers:
        sum = sum + i
    print("Average is : ",sum/len(numbers))

average(5,6,7,8,6,2,1,4,5,3)# we can take multiple value