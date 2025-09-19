from cryptography.fernet import Fernet


def write_key():

    key = Fernet.generate_key()
    with open("key.key", "wb") as file:
        file.write(key)

def load_key():

    with open("key.key", "rb") as read_file:
        key = read_file.read()
    return key

    #write_key()

key = load_key()
fernet = Fernet(key)

# ---------- PASSWORD FUNCTIONS ----------
def add_password():

    website = input("Enter the website name: ")
    user_name = input("Enter the username: ")
    password = input("Enter password: ")

    personal_information = f"{website}|{user_name}|{password}"
    en = fernet.encrypt(personal_information.encode())

    with open("passwords.txt", "a") as f:
        f.write(en.decode() + "\n")

    print("Password saved securely!")

def view_passwords():

    try:
        with open("passwords.txt", "r") as f:
            lines = f.readlines()

        if not lines:
            print("No passwords stored yet.")
            return

        print("\nStored Logins:")

        for line in lines:
            en = line.strip()
            de = fernet.decrypt(en.encode()).decode()
            website, username, password = de.split("|")

            print("Website:", website)
            print("Username:", username)
            print("Password:", password)
            print("-" * 30)


    except Exception as e:
        print("Error:", e)


# ---------- MAIN APP ----------
def main():
    master_pass = input("Enter master password: ")

    if master_pass != "admin123":
        print("Wrong master password!")
        return

    print("Access Granted!")

    while True:
        choice = input("\nChoose: (add / view / quit): ").lower()

        if choice == "add":
            add_password()
        elif choice == "view":
            view_passwords()
        elif choice == "quit":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please type add/view/quit.")

# ---------- RUN ----------
if __name__ == "__main__":
    main()
