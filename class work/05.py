# If a number is input through the keyboard, write a program to calculate the sum of its digits.
num = int(input('Enter no.: '))
num_str = str(num)#convert num into string
sum = 0
for i in num_str:
     sum = sum+int(i)#int(i) convert string into integer
print('The sum of its digits is : ',sum)