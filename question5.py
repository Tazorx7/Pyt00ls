import random

# characters for the password
key1=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
key2=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
key3=['0','1','2','3','4','5','6','7','8','9']
key4=['!','@','%','^','&','*','(',')','-','_','=','+','[',']','{','}',';',':','"',',','.','<','>','/','?','|','`','~','#','$'] 

def generate_password_strong():     # strong password function
    character_pool = key1+key2+key3+key4
    length = 12

    password=random.choices(character_pool,k=length)
    return ''.join(password)
    

def generate_password_medium():  # weak password function
    character_pool = key1+key2+key3
    length = 10

    password=random.choices(character_pool,k=length) 
     # password is generated randomly with the random() module and with the specific length
    return ''.join(password)


def main():
    print("Welcome to the Password Generator\n")
    choices=input("Would you like to add special characters to your password? (yes/no): ")
    if choices=='yes':
        password=generate_password_strong()
        print(f"Generated Strong Password: {password}")
    elif choices=='no':
        print("Password may be easy to guess")
        choices2=input("Are you sure you want to proceed without special characters? (yes/no): ") 
         # Due to security reasons i included a nested control statement to convince the user to use a strong password
        if choices2=='no':
            password=generate_password_strong()
            print(f"Generated Strong Password: {password}")
        password=generate_password_medium()
        print(f"Generated Medium Password: {password}")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")


main()
          
