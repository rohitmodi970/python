# Strings are immutable(we cannot change strings in python)
a="!!Harry !!!! Harry !!!Harry!!"
print(len(a))
print(a.upper())#copy the strings and converted into upper case
print(a.lower())#copy the strings and converted into lower case\

print(a.rstrip("!"))#the rstrip removes any trailling characters.

print(a.replace("Harry","John"))#replace()method replaces all occurance of a string with another string.
print(a.split("Harry"))#splits the given string at the specified instance and retuns the separated strings as list items

blogHeading = "introDuctioN to JaVa"
print(blogHeading.capitalize())

str1 ="Welcome to the Console!!!"
print(str1.center(100))
print(len(str1))
print(len(str1.center(50)))

print(a.count("Harry"))

print(str1.endswith("!!!"))
print(str1.endswith("to",4,10))

str2="he's name is Dan. He is an honest man."
print(str2)
print(str2.find("is"))#retuns the 1st index of "is"
# print(str2.index("ishh"))#throws error if "ishh" not found

str3="introDuctioNtojaVa234"
print(str3.isalnum())#entire string consists of A-Z,a-z,0-9. gives true

str4="Welcome"
print(str4.isalpha())#entire string consists of A-Z,a-z gives true

str5="hello world"
print(str5.islower())#entire list consists of lower case gives true  

str6="We wish you a Merry Christmas\n"
print(str6)
print(str6.isprintable())#\n is not a printable character

str7="      "#using space bar
print(str7.isspace())
str8="    "#using tab also retuns true
print(str8.isspace())

str9="World Health Organization"
print(str9.istitle())

str10="World health Organization"
print(str10.istitle())

str11="Python is a interpreter"
print(str11.startswith("Python"))

str12="Python Is A interpreter"
print(str12)
print(str12.swapcase())

str13="His name is dan. dan is an honest man"
print(str13.title())