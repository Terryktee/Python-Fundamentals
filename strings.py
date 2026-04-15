name =  input("Enter your full name: ")
result = len(name)

print(result)

result2 = name.find("o")
print(result2)

name.isdigit()
name.isalpha()
name.replace(name,"plizz")
name.count("-")

#Validate User input

username = input("Enter a username: ")
if len(username) >= 12 :
    print("User cant be more than 12 characters")
elif not username.find(" ") == -1:
    print("Your username can't contain spaces")
elif not username.isalpha():
    print("Your username can't contain numbers")
