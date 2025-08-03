#write a python program to translate a message into secret code language. use the rules below
#to tranlate normal English into secret code language

#coding:
#if the word contains atleast 3 characters, remove the first letter and append it at the end 
#now append three random character at the starting and the end
# else :simply reverse the string

#Decoding:
#if the word contain les than 3 character, reverse it
#else:
#    remove 3 random character from start and end. Now remove the last letter and append it to the beginnig 

# Your program should ask whether you want to code or decode

# Import string and random module
import string
import random

# Randomly choose a letter from all the ascii_letters
def code(messg):
     if len(messg)>=3:
      lst = []
      for i in range (3):
           lst.append(random.choice(string.ascii_letters))
      for j in range(1,len(messg)):
           lst.append(messg[j])
      lst.append(messg[0])
      for i in range (3):
           lst.append(random.choice(string.ascii_letters))

      code_lang = " ".join(lst)
      print(f"The message from agent is {code_lang}")
     else:
         lst1 = list(messg)
         lst1.reverse()
         lst1 = " ".join(lst1)
         print(f"The message from agent is {lst1}")

def decode(code_messg):
     if len(code_messg)>=3:
         
       lst = list(code_messg)
       decode_lan = []
       decode_lan.append(code_messg[len(code_messg)-4])
       for i in range (3,len(code_messg)-4):
            decode_lan.append(code_messg[i])
            # print(decode_lan)

       decode_lan = " ".join(decode_lan)
       print(f"The message from agent is {decode_lan}")
     else:
        lst1 = list(code_messg)
        lst1.reverse()
        lst1 = " ".join(lst1)
        print(f"The message from agent is {lst1}")

choice = int(input("PRESS 1 for CODING  \n PRESS 0 for DECODING : "))
if choice == 1:
    message1 = input("Enter your message for coding : ")
#     words = message1.split(" ")
    code(message1)
    print("THANKS for visiting US!")
elif choice == 0:
    message2 = input("Enter your message for decoding : ")
    decode(message2)
    print("THANKS for visiting US!")
else:
    print("WRONG choice")
    print("OR ,\n Try after sometime")


# strnig slicing concept
# not well answered
# try to  make it again and better
 



