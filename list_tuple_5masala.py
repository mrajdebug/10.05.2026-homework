import os
os.system ("cls")

tuple1 = [ [1,2,3], [4,5,6], [10,11,12], [7,8,9] ]


max = tuple1[0]

for i in tuple1:
    if sum(i) > sum(max):
        max = i

print(max)
