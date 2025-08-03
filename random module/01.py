import random as ran
num = ran.randint(1,10)#here 1 and 10 included
print(num)
num2 = ran.randrange(1,3)#here 3 is nt included
print(num2)
num3 = ran.random()# float no. in range 0-0.999
print(num3)
num4=ran.uniform(1,3)#this gives float no.
print(num4)
l=[2,5,90,-5,88,6]
num5 = ran.choice(l)
ran.shuffle(l)
print(l)