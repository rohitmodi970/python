# Write a program that reads integers from the user and stores them in a list. Your program should 
# continue reading values until the user enters 0. Then it should display all of the values entered by the 
# user (except for the 0) in order from smallest to largest, with one value appearing on each line.
n = []

while True:
    ele = int(input("Enter integers (except for 0): "))
    if ele == 0:
        break
    n.append(ele)

n.sort()

print("Values entered by the user:")
for value in n:
    print(value)
