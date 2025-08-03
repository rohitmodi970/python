a=input("enter a no.between 1 to 9")
try:
  if int(a)>9 or int(a)<1:
    raise ValueError("you have entered a no. out of range")
  else:
    print("CORRECT")

except:
  if a=="quit":
    print("correct")
  else:
    raise ValueError
    print("ONCE AGAIN ERROR RAISED")
finally:
  print("sucessful")
