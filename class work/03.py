# The length and breadth of a rectangle and radius of a circle are input through the keyboard. 
# Write a program to calculate the area and perimeter of the rectangle, and the area and 
# circumference of the circle.
a= int(input('Enter length of a rectangle: '))
b= int(input('Enter breadth of a rectangle : '))
c= int(input('Enter radius of a circle : '))
print('The area and perimeter of the rectangle is',(a*b),'and',2*(a+b) )
print('The area and circumference of the circle is ',3.14*c*c,'and',2*3.14*c)