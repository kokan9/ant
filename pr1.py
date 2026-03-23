s = input("Enter a String: ")

# count letters
a = s.count('a')
b = s.count('b')
c = s.count('c')

# check condition
if a % 3 == 0 or b % 3 == 0 or c % 3 == 0:
    print("STRING IS ACCEPTED")
else:
    print("NOT ACCEPTED")