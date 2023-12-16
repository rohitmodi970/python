# Write a program to find out the summation of n numbers.
n= int(input('Enter the no. of numbers: '))
sum=0
for i in range(n):
     num= int(input('Enter the no. of numbers: '))
     sum = sum + num
print('The summation of n numbers is',sum)