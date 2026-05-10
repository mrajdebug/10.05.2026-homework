import os
os.system ("cls")

list = [1, 2, 3, 4]
string = input("So`z kiriting: ")

yangi_list = []

for i in list:
    yangi_list.append(string + str(i))

print(yangi_list)