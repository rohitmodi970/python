def welcome():
  print("Hey you are welcome my friend")

# welcome()
# agar hum log harry ko import kara too harry.py ka ka code bhi run ho jata hai ---> too stop this  or avoid this 
if __name__== "__main__":
    welcome()

# print(__name__)
# __name__ hai kya yea?
# yea __name__ ka matlab yyea kaha se print ho raha hai 
# agar __main__ print ho raha hai esska matlab yea main se print ho raha hai (or, yea yahi se run kiya ja raha hai)

# matlab __name__== "__main__" 
#  hum log  ek check laga deta hai  ,if __name__== "__main__" hai eeska mmmatlab eesko yahi se run kiya ja raha  hai  aur kyooki iisko yahi se run kiya ja raha hai issliya hu welocome() ko run karenga 

# agar issko yahi se run nahi kiya ja raha hai --> to hum welcome ko run nahi karenga

# or
# The if __name__== "__main__" idiom is a common pattern used in python scripts to determine whether the scripts is being run directly or being imported as a module into another scripts .

# if __name__== "__main__": ko use kar na chhiyye
# yea sirf function ko import ka ne deta hai 
# let kisis dost(or not recognisable) ne tummhe file bheja aur tune import kar liya too hoo sakta hai tum hara pura data delete kar sakta hai and pythoon is capable of doing this
#  soo use this for safety purpose also i.e, if __name__== "__main__":