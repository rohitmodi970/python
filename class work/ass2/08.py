# Write a program that reads integers from the user and stores them in a list. Use 0 as a sentinel value
# to mark the end of the input. Once all of the values have been read your program should display 
# them (except for the 0) in reverse order, with one value appearing on each line.
n = []

while True:
    ele = int(input("Enter integers (except for 0): "))
    if ele == 0:
        break
    n.append(ele)

n.sort()
n.reverse()
print("Values entered by the user:")
for value in n:
    print(value)