import time
timestamp = time.strftime("%H:%M:%S:%MS")
print(timestamp)
name = input("Enter your name : ")
timestampH = time.strftime("%H")
# print(timestampH)
# timestampM = time.strftime("%M")
# timestampS = time.strftime("%S")
if(int(timestampH)>=00 and int(timestampH)<12):
    print("Good Morning ",name)
elif(int(timestampH)>=12 and int(timestampH)<15):
    print("Good Afternoon ",name)
elif(int(timestampH)>=15 and int(timestampH)<18):
    print("\"Good Evening\" ",name)
elif(int(timestampH)>=18 and int(timestampH)<=23):
    print("Good Night ",name)
else:
    print("Something wrong")