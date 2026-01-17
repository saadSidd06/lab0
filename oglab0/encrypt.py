"""
Lab 0
Uses the Caesar Cypher to encrypt an inputted password
Author: Saad Siddiqui
When: Tuesday, January 13, 2026
"""

# Store encryption code for use later
ENCRYPTION_SOURCE = r"7elL2GJVkrv0dQ%Eb?N6uw*#t!@hYAop&O^a3FWCyKUT4PR5zBjDH8XgZnf9qMm1cSIsi$x "
alphabet_list = "abcdefghijklmnopqrstuvwxyz"
uppercase_alphabet_list = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
number_list = '0123456789'
special_list = '!@#$%^&*?'

# HELPER FUNCTIONS
def verify_password(password):
    """
    Ensures that the inputted password follows the given requirements, and lets 
    user know when it doesn't
    No return value
    """

    # Perform checks for each requirement for the password

    space = 0
    uppercase = []
    lowercase = []
    numeric = []
    special = []
    invalid = set()    # invalid is a set to prevent duplicates, also you can't just make an empty set
    issues = False
    for character in range(len(password)):
        if password[character] == " ":
            space += 1
        if password[character] in uppercase_alphabet_list:
            uppercase.append(password[character])
        if password[character] in alphabet_list:
            lowercase.append(password[character])
        if password[character] in number_list:
            numeric.append(password[character])
        if password[character] in special_list:
            special.append(password[character])
        if password[character] not in alphabet_list and password[character] not in uppercase_alphabet_list and password[character] not in number_list and password[character] not in special_list and password[character] != " ":   # Character is in invalid
            invalid.add(password[character])

    # Decide if there are issues or not
    if space != 0 or len(password) < 8 or len(uppercase) == 0 or len(lowercase) == 0 or len(numeric) == 0 or len(invalid) != 0:
        print("Issues:")
        issues = True

    # List all the issues - if this was for marks then I would've functionized this piece
    if len(password) < 8:
        x = ("       Password must contain at least eight characters")
        print(x)
    if space != 0:
        x = ("       Password cannot have spaces")
        print(x)
    if len(uppercase) == 0:
        x = ("       Missing an uppercase letter in the password")
        print(x)
    if len(lowercase) == 0:
        x = ("       Missing a lowercase letter in the password!")
        print(x)
    if len(numeric) == 0:
        x = ("       Missing a digit in the password")
        print(x)
    if len(special) == 0:
        x = ("       Missing a special character in the password")
        print(x)
    if len(invalid) != 0:
        string = ", ".join(invalid)
        if len(invalid) == 1:
            x = (f"       {string} are not allowed in the password")
            print(x)
        else:
            x = (f"       {string} are not allowed in the password")
            print(x)

    # Reset password
    if issues == True:
        print("")
        print("Please enter a strong and valid password.")
        password = input("Enter a different password: ")
        print("")
        issues = False
        password = verify_password(password)
    return password

def perform_shift(shift, password):
    """
    Left shift the password based on the ENCRYPTION_SOURCE provided. Stores shifted_password in a .txt file.
    No return value
    """
    shifted_password = ""

    for n in range(len(password)):
        # Find where the character exists in ENCRYPTION_SOURCE
        index = 0
        while ENCRYPTION_SOURCE[index] != password[n]:
            index = index + 1
        shifted_index = index - int(shift)
        shifted_password = shifted_password + ENCRYPTION_SOURCE[shifted_index]
    return shifted_password

def main():
    shift = input("Enter the encryption key: ")
    with open("saved_passwords.txt", "a") as file:
        file.write(shift + '\n')
    end = False
    while end == False:
        print("")
        website = input("Enter website: ").lower()
        website = website.strip()
        password = input("Enter password: ")
        print("")

        password = verify_password(password)    # If the first password is not accepted, make sure that it is replaced by the new one
        password = (perform_shift(shift, password))
        shifted_website = perform_shift(shift, website) # This should work fine for the website too

        # Add to files
        with open("saved_passwords.txt", 'a') as file:
            file.write(shifted_website + '\n')
            file.write(password + '\n')
        print("Password for " + website + " has been encrypted and stored successfully")
        choice = input("Add another password?: (y/n): ")
        if choice == 'n':
            end = True
            print("Goodbye!")

main()