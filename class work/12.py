# Write a program to Calculate sin(x) series: x -x^3/3! + x^5/5! - ........
import math
x= int(input('Enter value of x: '))
n = int(input('Enter value of n: '))
sum = 0
f =1
for i in range(1,n+1):
     print(i)
     sum=sum+((-1)**i)*(-x**(2*i-1))/math.factorial(2*i-1)
print('The value of Summation Series is',sum)