import random
letters=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z','a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','@','$','%','*','+']
#ran_letters=random.shuffle(letters)
#ran_letters=random.shuffle(numbers)
#ran_symbols=random.shuffle(symbols)
len_number = int(input("How many digit do you want in your password "))
len_letters = int(input("How many letter do you want in your password "))
len_symbols = int(input("How many symbols do you want in your password "))

password = ""
for char in range(1, len_letters +1):
  password += random.choice(letters)

for char in range(1, len_number +1):
  password += random.choice(numbers)

for char in range(1, len_symbols +1):
  password += random.choice(symbols)

print(f"your passward is :- {password}")
print(type(password))

