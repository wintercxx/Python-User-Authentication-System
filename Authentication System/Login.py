import os
import hashlib

userdata = 'user.txt'

def user_name(userID):
    if not os.path.exists(userdata):
        return False
    with open(userdata, 'r') as f:
        return any(line.startswith(f"{userID}:") for line in f)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def signup():
    userID =input("Create UserID:")
    if user_name(userID):
        print("UserID already exists. Please try again.")
        return
    password = input("Create Password:")
    with open(userdata, 'a') as f:
        f.write(f"{userID}:{hash_password(password)}\n")
    print("Sign Up successful!")


def signin():
    if not os.path.exists(userdata):
        print("The UserID or Password is incorrect. Please try again.")
        return
    
    userID = input("UserID:")
    password = input("Password:")
    hsh = hash_password(password)
    with open(userdata, 'r') as f:
         for line in f:
             if line.strip() == f"{userID}:{hsh}":
                 print("Sign In successful!")
                 return
    
    print("The UserID or Password is incorrect. Please try again.")

def main():
    path = {'1': signup, '2': signin, '3': exit}
    while True:
        print("\n1. Sign Up\n2. Sign In\n3. Exit")
        options = input("Enter your option:")
        selected = path.get(options)
        if selected:
            selected()
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()