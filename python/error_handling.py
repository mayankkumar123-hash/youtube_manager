# enumerate in python
# fruits = ["apple", "banana", "orange"]

# for index, fruit in enumerate(fruits):
#     print(index, fruit)

# example 2
# fruits = ["apple", "banana", "orange"]

# for index, fruit in enumerate(fruits, start=1):
#     print(index, fruit)

# example 3
# word = "python"

# for i, ch in enumerate(word):
#     print(i, ch)

# without enumerate
# fruits = ["apple", "banana", "orange"]

# for i in range(len(fruits)):
#     print(i, fruits[i])

# for i, fruit in enumerate(fruits):
#     print(i, fruit)


# # converting to list
# number = ["a", "b","c"]
# print(list(enumerate(number)))

# x = ("Masala" ,"lemon", "ginger")
# y = enumerate(x)
# print(y)

# print(list(y))

# opening of afile in read , write mode

file = open('youtube.txt', 'w')
# method 1 to open and write in afile
try:
    file.write('chai aur code')
finally:
    file.close()

# method 2 to  open and write in afile
with open('youtube.txt','w') as file:
    file.write('chai aur python')


# C:\Users\HP\OneDrive\Desktop\python practice\youtube_manager>