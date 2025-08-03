import re
# pattern = r"[A-Z]+yclones"
pattern = r"[a-z]+yclone"

text = '''
In meteorology, a cyclone (/ˈsaɪ.kloʊn/) is a large air mass that rotates around a strong center of low atmospheric pressure, counterclockwise in the Northern Hemisphere and clockwise in the Southern Hemisphere as viewed from above (opposite to an anticyclone).[1][2] Cyclones are characterized by inward-spiraling winds that rotate about a zone of low pressure.[3][4] The largest low-pressure systems are polar vortices and extratropical cyclones of the largest scale (the synoptic scale). Warm-core cyclones such as tropical cyclones and subtropical cyclones also lie within the synoptic scale.[5] Mesocyclones, tornadoes, and dust devils lie within the smaller mesoscale.
'''
# match1 = re.search(pattern ,text)#it stop on 1st match
# print(match1)

match2 = re.finditer(pattern,text)
for matches in match2:
    print(matches)

# import re 
  
# s = 'A computer science portal for python' 
# match = re.search(r'portal', s) 
# print('Start Index:', match.start()) 
# print('End Index:', match.end()) 

# s = 'repeat.forrepeat' 
# without using \ 
# match = re.search(r'.', s) 
# print(match) 
# using \ 
# match = re.search(r'\.', s) #for special character
# print(match) 

s = 'repeat.forrepeat'  
# # using ^ 
# match = re.search(r'^e', s) #for start from beg character
# print(match) 
  
# using $ 
match = re.search(r't$', s) #for start from beg character
print(match) 