#READLINES()

# f = open('myfile.txt','r')
# while True:
#     line  = f.readline()
#     if not line :
#         break
#     print(line)

# f = open('marks.txt','r')
# i =0
# while True:
#     i+=1
#     line  = f.readline()
#     if not line :
#         break
#     m1 = int(line.split(",")[0])
#     m2 = int(line.split(",")[1])
#     m3 = int(line.split(",")[2])

#     print(f"Marks of student {i} in english : {m1}")
#     print(f"Marks of student {i} in Math : {m2}")
#     print(f"Marks of student {i} in SST : {m3}")
#     print(line)

# writelines

# f = open('myfile2.txt','w')#in write method if file is not present it will create automatically
# lines = ['line1\n','line2\n','line3\n','line4\n',]#\n for new lines
# f.writelines(lines)
# f.close()

f = open('myfile2.txt','w')#in write method if file is not present it will create automatically
lines = ['line01','line2','line3','line4',]#\n for new lines
for line in lines:
    f.writelines(line+'\n')# loop for new lines ,too handle for large files
f.close()