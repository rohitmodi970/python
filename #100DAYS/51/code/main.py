#if u want to edit  character in file u can use seek object
#seek & tell
# with open ('file.txt','r') as f:
#     print(type(f))
#     f.seek(10)#Move to the 10th byte in the file
#     print(f.tell())
#     data = f.read(5)#read the next 5 bytes
#     print(data)#print next 5 byte

with open ('sample.txt','w') as f:
    f.write('Hello World!')
    f.truncate(5)#it will delete all exept 1st  5 byte(or 1st  5 character)

with open ('sample.txt','r') as f: 
    print(f.read()) 