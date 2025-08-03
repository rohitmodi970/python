import os

folders = os.listdir("data")  # tooo print the folders in terminal
print(folders)

# for folder in folders: # too print folder ka  andar ka folders
#     print(folder)

# tooo print folder ka ander ka context or text
for folder in folders: # too print folder ka  andar ka folders
    print(folder)
    print(os.listdir(f"data/{folder}"))
# by this method u can easily search in your computer (like app apna windows search se  khus nahi hoo ):) 


#to print current directory or app khis file ma kaam kar rahe hoo
print(" ur current dirctory")
print(os.getcwd())

# if you want change ur directory or file app chahe too dusra file pa kaam kar na
os.chdir("C:/Users")
print(os.getcwd())