fruit="Mango"
len1=len(fruit)
print("Mango is a ",len1,"letter word.")
pie= "ApplePie"
print(pie[0:4])#[x:y]=including x but not y
print(pie[2:6])
print(pie[:4])#python automatically takes 0
print(pie[2:])#python automatically takes last letter number
print(pie[0:8])

print(pie[0:-3])#both work 
print(pie[0:len(pie)-3])#same

print(pie[-2:8])
print(pie[len(pie)-2:8])

print(pie[-3:-1])#print(pie[len(pie)-3:len(pie)-1])
print(pie[len(pie)-3:len(pie)-1])

#Quick quiz
nm = "Harry"
print(nm[-4:-2])
#print(nm[len(nm)-4:len(nm)-2])
#len(nm)=5
#1:3
#result=ar