# Write a program to print the frequency of occurrence of each element in a list
lst = [5,4,6,9,8,7,1,2,3,5,4,6,'harry',7,'Harry',9,4,4,2,5,'RKM']
for i in lst:
     print("The occurrence of" ,i,"in a given list is : ",lst.count(i))#lst.count() has time complexity is O(n) and for loop  is also is O(n). So, this program has time complexity is O(n^2)
#2 mathod
print("\nMethod 2")
lst = [5, 4, 6, 9, 8, 7, 1, 2, 3, 5, 4, 6, 'harry', 7, 'Harry', 9, 4, 4, 2, 5, 'RKM']

frequency_dict = {}
for item in lst:
    if item in frequency_dict:
        frequency_dict[item] += 1
    else:
        frequency_dict[item] = 1

for key, value in frequency_dict.items():
    print(f"The occurrence of {key} in the given list is: {value}")
