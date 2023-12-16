# Write a program for the series: 1+ (x1)/1! + (x2)/2! + (x3)/3! +....+(xn)/n!
x= int(input('Enter value of x: '))
n = int(input('Enter value of n: '))
sum = 0
f =1
for i in range(0,n+1):
     if i>1:
          f=f*(i)
     sum=sum+(x**i)/f
print('The value of Summation Series is',sum)
