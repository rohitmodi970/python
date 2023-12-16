#python 3.7 onwards dic are ordered and before unordered

# dic = {
#      233: "Ashwani",
#      322:"Saurabh",
#      32:"Shreya",
#      1:"RKM"
# }

# print(dic[233])
# print(dic[32])
# print(dic[1])

info = {'name':'Karan','age':19,'Eligible':True}
# print(type(info))
# print(info)
# print(info['name'])#it will throw error if name is not present
# print(info.get('name'))#it will not throw error if name is not present

# print(info.keys())
# print(info.values())

# # for key in info.keys():
# #      print(info[key])
# for key in info.keys():
#      print(f"The value corresponding to the key {key} is {info[key]}")

print(info.items())
for key, value in info.items():
     print(f"The value corresponding to the key {key} is {value}")
