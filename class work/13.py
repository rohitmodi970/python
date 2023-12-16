#  Write a program to find out the factorial of a number.
num=int(input('Enter no. : '))
facto=1
for i in  range(1,num+1):
     facto=facto*i
print('The factorial of',num,'is',facto)