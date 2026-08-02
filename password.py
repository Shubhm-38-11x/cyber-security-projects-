import random 
import string

length = int(input("Enter length of password:-"))

letters = string.ascii_letters
digits = string.digits

sel_list = letters + digits 
password_len = 10
Shubham = ''

for i in range(password_len):
  Shubham+= ''.join(random.choice(sel_list))

print(Shubham)