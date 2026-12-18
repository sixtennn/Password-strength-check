import string

def password_strength_check(password, unique):
    length = len(password)
    length_strength = 0
    unique_strength = 0
    complexity_strength = 0

    if length <= 8:
        length_strength += 1
    elif length <= 10:
        length_strength += 2
    elif length <= 12:
        length_strength += 3
    elif length <= 14:
        length_strength += 4
    elif length >= 15:
        length_strength += 5

    if unique == True:
        unique_strength += 3

    if any(char.isdigit() for char in password):
        complexity_strength += 1

    if any(char in string.punctuation for char in password):
        complexity_strength += 1

    total_psw_strength = length_strength + unique_strength + complexity_strength
    print(f"your password scored {total_psw_strength}/10")

    if total_psw_strength < 10:
        print("To improve password strength improve the following: ")

    if length_strength < 5:
        print("use a longer password")
    if unique == False:
        print("use a unique password")
    if complexity_strength < 2:
        print("add a mix of numbers and symbols")

password = input("What is ur password: ")
unique = input("Is ur password unique(y/n): ").lower()
if unique == "y":
    unique = True
elif unique == "n":
    unique = False
else:
    print("Error, please enter y/n")
    exit()

password_strength_check(password, unique)