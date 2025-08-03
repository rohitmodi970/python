import os

if(not os.path.exists("data")):
    os.mkdir("data") # it wiil create folder


for i  in range(0,100):
    # os.rename(f"sourse" ,f"destination" )
    os.rename(f"data/day{i+1}" ,f"data/Tutorial{i+1}" )

#for depth : https://stackoverflow.com/questions/2724348/should-i-use-import-os-path-or-import-os