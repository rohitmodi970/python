# Write a program that takes a character (i.e., a string of length 1) and tells the user if the character is a 
# vowel or not.
n=input("Enter a character : ")
vowels = ['a','e','i','o','u','A','E','I','O','u']
# for i in lst:
#      if i == n:
#           print("the character is a vowel")
#           break
# else:
#      print("the character is not a vowel")


if n in vowels:
    print("The character is a vowel.")
else:
    print("The character is not a vowel.")
