
# Instructions for the user
print("Choose a number according to your need: ")
print("1. Multiplicative Table of n.")
print("2. Count number of vowel in a String and return them in list.")
print("3. Generate the password for user according to his will.\n")


# Taking instructions from the user 
num = int(input("Enter your choice: "))

# Matching the value
match(num):
    case 1:
        a = int(input("\n\nEnter a number you want the multiplicative table of: "))
        print(f"\n\nMultiplicative table of {a}:\n")
        i = 1
        while i <= 10:
            print(f"{a} * {i} = {a*i}")
            i = i + 1
        print("\nRead well!\n\n")
    
    case 2:
        l = []
        name = (input("\n\nEnter the string you want to count the vowel of: ")).lower()        
        vow = 0
        for i in name:
            if i == "a" or i =="e" or i =="i" or i =="o" or i =="u":
                l.append(i)
                vow +=1
        print(f"Number of vowel in {name} is {vow}")
        print(f"Vowels are:", end="")
        for i in l:
            if i == l[-1]:
                print(f"{i}", end="")
            else:
                print(f"{i} ,", end="")
        print("\n\n")    
            
            
    case 3:
            import random
            import string
            a = int(input("\nEnter the desired length of your password: (more than 8): "))
            if a>=8:
                characters = string.ascii_letters + string.digits + string.punctuation
                password = ''.join(random.choice(characters) for i in range(a))
                print(f"\nPassword for you: {password}\n\n")
            else:
                print("Password needs to be more than or equal to 8")
                
    
    case _:
        print("Provide proper informations!!")