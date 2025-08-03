# import math
# result = math.sqrt(9)
# print(result)

# if you want to import only one funtion
#recommended for beginner
# from math import sqrt, pi
# result2 = sqrt(9) * pi
# print(result2)

# from math import *
#it is generally not recommended for beginner
#it can lead to confusion and make 
#it harder to understand where specific and function coming from
#we are importing everything

# result3 = sqrt(9)*pi
# print(result3)

# as keyword
# method-1
# from math import sqrt as s
# result4 = s(9) 
# print(result4)
#method-2
# import math as m
# result4 = m.sqrt(9)
# print(result4)

#dir function use to view the names of the function and variables
# import math
# # from rkm import welcome, rkm
# from rkm import *
# print(dir(math))
# print(math.nan,type(math.nan))
# welcome()
# print(rkm)
import math
import rkm as harry
print(dir(math))
print(math.nan,type(math.nan))
harry.welcome()
print(harry.rkm)