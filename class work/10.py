# Write a program for the series: 1 + x + x2 + x3 + .... +xn
x= int(input('Enter value of x: '))
n = int(input('Enter value of n: '))
sum = 1
for i in range(1,n):
     sum=sum+x**i
print('The value of Summation Series is',sum)
