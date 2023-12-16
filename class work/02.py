# Find the largest number among three numbers.
a= int(input('Enter 1st no. : '))
b= int(input('Enter 2nd no. : '))
c= int(input('Enter 3rd no. : '))
max = a
if(b>=max):
     max=b
if(c>=max):
     max=c
print('The largest number among three numbers is ',max)     