# Write a program to represent marks gradation system.
marks = int(input('Enter marks obtained : '))
if(marks>90):
     print("You got 'A' grade")
elif(marks<=90 and marks >80):
     print("You got 'B' grade")
elif(marks<=80 and marks >70):
     print("You got 'C' grade")
elif(marks<=70 and marks >60):
     print("You got 'D' grade")
elif(marks<=60 and marks >=40):
     print("You got 'E' grade")
elif(marks<40):
     print("You got 'F' grade")