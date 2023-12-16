# Write a program to find out the summation of the digits of a number in iterative way until the 
# number becomes one-digit number.
num = int(input('Enter no.: '))
num_str = str(num)#convert num into string
while len(num_str)>1:
       sum = 0
       for i in num_str:
           sum = sum+int(i)#int(i) convert string into integer
           num_str=str(sum)

print('The sum of its digits until the number becomes one-digit number is : ',num_str)