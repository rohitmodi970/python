import os

if(not os.path.exists("data")):
    os.mkdir("data") # it wiil create folder


for i  in range(0,100):
    os.mkdir(f"data/day{i+1}") # it wiil create 100 folder in data file of name day1 - day100
# too rename this day folder