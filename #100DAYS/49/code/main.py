#w = writing
#r = reading
#a = append
#rt = open as a read text file
#rb = open as a read binary file


# READING A FILE
# f = open('myfile.txt')# read mode is default
# f = open('myfile.txt','rb')
# text = f.read()
# print(text)
# f.close()#remm too close the file

#WRITING A FILE
#agar kisi file ma kucj phele se lekha hua hai aur phir ussma write karta hai too phele text delete hoo jayega

# f = open('myfile2.txt','w')
# f.write("Hello, world!")
# f.close()

#APPENDING
f = open('myfile3.txt','a')
f.write("Hello, world!")
f.close()

# with statement (by this method  file close default hota hai)
with open('myfile3.txt','a') as f:
    f.write("Hey I am inside with ")