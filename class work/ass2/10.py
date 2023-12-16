# . A pangram is a sentence that contains all the letters of the English alphabet at least once, for 
# example: The quick brown fox jumps over the lazy dog. Your task here is to write a program to 
# check a sentence to see if it is a pangram or not.
def Remove2(lst2):
    return list(set(lst2))
lst= 'The quick brown fox jumps over the lazy dog'
print(lst)
n = Remove2(lst)
if len(n)>=26:
    print("it is a pangram")
else:
    print("it is not a pangram")