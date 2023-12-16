#Tuples are unchangeable we can not alter them after creation
# simmilar to list but we cannot change it after creating(we cannot insert ,delete,sort,.....) tuple and all operation
# tuple are immutable
# tup = (4,5,6)

# print(type(tup),tup)

# tup = (4)
# print(type(tup),tup)# class = int not tuple bcz python consider as a int

# tup = (4,)
# print(type(tup),tup) # class = tuple not int so , rem to add comma in 1st element in tuple

tup = (4,9,5,6,"Harry")
print(type(tup),tup)
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[4])

if 9 in tup:
     print("Yes 9 is present in this tuple")

tup2 = tup[1:4]
print(tup2)
