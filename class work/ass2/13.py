#Write a program that capitalizes all the vowels in a string
def capital(s):
    vowels = ['a', 'e', 'i', 'o', 'u']
    result = ""

    for char in s:
        if char.lower() in vowels:
            result += char.upper()
        else:
            result += char

    print(result)

input_string = input("Enter a string: ")
capital(input_string)
