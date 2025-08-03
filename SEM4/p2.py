# f = open('sample.txt','r')
# text = f.read()
# print(text)

# f = open('sample.txt','a')
# f.write('\n Is this correct')
# f.close()
# text = f.read()
# print(text)

# with open('sample2.txt','w') as f:
#     f.write('Hellooooooooooooooooo RKM')

# with open('sample3.txt','w') as f:
#     f.write('45,68,96\n88,99,46\n96,36,78')

# f = open('sample3.txt','r')
# lines = f.readlines()
# for line in lines:
#     m1 = line.split(",")[0]
#     m2 = line.split(",")[1]
#     m3 = line.split(",")[2]

#     print(f"Marks in English is: {m1}")
#     print(f"Marks in Math is: {m2}")
#     print(f"Marks in Python is: {m3}")

#     print(line)
i =0
f = open('sample.txt','w')
while True:
    f.write('\n Is this correct')
    i=i+1
    if  i == 50:
        break
f.close()
# text = f.read()
# print(text)
