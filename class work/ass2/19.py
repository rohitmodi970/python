# Ask user to give integer inputs to make a list. Store only even values given and print the list.
lst = []
print("Enter 10 integers: ")
for i in range(0,10):
     ele = int(input(f"\nEnter {i+1} element : "))
     if ele%2 ==0:
          lst.append(ele)
print(f"We stored only even integers: {lst}")