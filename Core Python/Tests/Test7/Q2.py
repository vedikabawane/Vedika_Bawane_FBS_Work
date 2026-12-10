# Write a Python program that takes a list of strings as input and
# returns a new list containing the uppercase versions of the strings
# using list comprehension.


# Take list of strings from user
n = int(input("Enter number of strings: "))

lst = []

for i in range(n):
    s = input("Enter string: ")
    lst.append(s)

# Convert strings into uppercase using list comprehension
new_lst = [s.upper() for s in lst]

print("Original List:", lst)
print("Uppercase List:", new_lst)
