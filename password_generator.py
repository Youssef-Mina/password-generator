import secrets
import string

chars=string.ascii_letters

def pass_gen(c, s):
    result=""
    for _ in range(s):
        result+=secrets.choice(c)

    return result


digit_char=input("Do you want Digits? y/n  ").lower()
sym_char=input("Do you want symbols? y/n  ").lower()

if digit_char == "y":
    chars+=string.digits
    print("DIGITS✅")
else:
    print("DIGITS❌")

if sym_char == "y":
    chars+=string.punctuation
    print("SYMBOLS✅")
else:
    print("SYMBOLS❌")

    
try:
    size_char=int(input("Enter Length of Password: "))

    if size_char<=0:
        print("Length must be Positive")
    else:
        password=pass_gen(chars,size_char)
        print(f"Your Password is {password}")
except ValueError:
    print("Length must be valid number")


