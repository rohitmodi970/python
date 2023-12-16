# Write a program, which will find all such numbers between 1000 and 3000 (both included) such that 
# each digit of the number is an even number. The numbers obtained should be printed in a comma-separated sequence on a single line.
lst = []

for num in range(1000, 3001):
    # Check if all digits in the number are even
    if all(int(digit) % 2 == 0 for digit in str(num)):#This checks if all digits in the current number are even. 
     # It converts each digit to an integer (int(digit)) and checks if it's divisible by 2 (% 2 == 0).
        lst.append(num)

# Print the result as a comma-separated sequence on a single line
print(','.join(map(str, lst)))



