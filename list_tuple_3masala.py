import os
os.system ("cls")

tuple1 = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

for i in range(len(tuple1)):
    tuple1[i] = tuple1[i][:-1] + (100,)

print(tuple1)