s1 = {1,2,4,5}
s2 = {6,1,3,7,8,9}
print(s1.union(s2))
s1.update(s2)
print(s1,s2)

c1 = {"Tokyo","Madrid","Berlin","Delhi"}
c2 = {"Tokyo","Seoul","Kabul","Madrid"}
# cities = c1.intersection(c2)
# print(cities)
c1.intersection_update(c2)
print(c1,c2)

# AdeltaB
c3= c1.symmetric_difference(c2)
print(c3)
print(c1.isdisjoint(c2))#disjoint means no elemen in common

print(c1.issuperset(c2))

print(c1.issubset(c2))
 
c1.add("Dalsinghsarai")
print(c1)

c2.remove("Tokyo")#if tokyo is not present it will throw errror
print(c2)

c1.discard("Madrid")#if madrid is not present it will not throw errror
print(c1)

item = c1.pop() #any value or word will pop randomly
print(c1)
print(item)

del c1#delete the set

c2.clear()#delete all element present in set but it will not delete the set
print(c2)

info = {"Carla",19,False,5.8}
if "Carla" in info:
     print("Carla is present")
else:
     print("Carla not present")