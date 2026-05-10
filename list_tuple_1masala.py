import os
os.system ("cls")

a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

sonlar = []

for i in range(a, b):
    if i % 2 == 0:
        sonlar.append(i)

print("Sonlar: ", sonlar)