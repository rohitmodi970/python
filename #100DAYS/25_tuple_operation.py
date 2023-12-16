# # we can cannot change items in tuple in direct way but we can change it by indirect way with the help of list
# countries = ("Spain", "Italy","Thailand","Spain","India","USA")
# print(countries)
# temp = list(countries)
# temp.append("Russia")  # add item
# temp.pop(3)    #remove item
# temp[2] = "Finland" # change item
# countries = tuple(temp)
# print(countries)

# countries = ("Shrilanka", "Italy","Vietnam","Spain","India","England")
# countries2 = ("Bangladesh","Pakistan","China")
# southeastAsia = countries + countries2
# print(southeastAsia)

tuple1 = (0,1,3,4,5,6,84,3,23,45,56,3,23)
# res = tuple1.count(3)
# res = tuple1.index(3)
# res = tuple1.index(3 , 4 ,8) # search for 3 from index 4 to 8
res = len(tuple1)
print('Count of 3 in tuple1 is : ', res)
