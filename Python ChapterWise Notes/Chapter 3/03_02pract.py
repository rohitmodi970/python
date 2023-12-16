name = input("Enter Your Name : ")
date = input("\nEnter Date : ")
letter = '''Dear <|NAME|> , 
You are selected!

Date: <|DATE|>
'''
letter = letter.replace("<|NAME|>",name)
letter = letter.replace("<|DATE|>",date)

print(letter)