"""
Lab 0
Uses the Caesar cypher to decrypt stored passwords from a .txt file
Author: Saad Siddiqui
When: Saturday, January 17, 2026
"""

# Store encryption code for use later
ENCRYPTION_SOURCE = r"7elL2GJVkrv0dQ%Eb?N6uw*#t!@hYAop&O^a3FWCyKUT4PR5zBjDH8XgZnf9qMm1cSIsi$x "
alphabet_list = "abcdefghijklmnopqrstuvwxyz"
uppercase_alphabet_list = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
number_list = '0123456789'
special_list = '!@#$%^&*?'

def reverse_shift(line, shift):
    """
    Reverse the shifting to return the original shifted object
    Returns translated_line, which is a string
    """    
    translated_line = ""
    # Find where the character is in the encryption source
    index = 0
    for character in range(len(line)):
        while line[character] != ENCRYPTION_SOURCE[index]:
            index += 1
        unshifted_index = index + shift
        if unshifted_index > 72:
            unshifted_index = unshifted_index - 72
        translated_line = translated_line + ENCRYPTION_SOURCE[unshifted_index]
        index = 0

    return translated_line

def reverse_shift_list(text):
    """
    Uses reverse_shift to collect and store translated lines into the translations dictionary
    Returns translations, which is a dictionary
    """
    # Remember that the first entry in text will be the shift value
    translations = {}
    shift = int(text[0])
    for line in range(1, len(text), 2): # make sure that we don't include the shift value and that we increment by 2
        website = reverse_shift(text[line], shift)
        password = reverse_shift(text[line + 1], shift)
        translations[website] = password
    return translations

def read_file(filename):
    """
    Read through the file
    Returns text, which is a str
    """
    text = []
    file = open(filename, 'r')
    for line in file:
        text.append(line)
    file.close()
    for n in range(len(text)):
        text[n] = text[n].replace("\n", "")
    return text

def search_for_website(website, translations):
    '''
    Search for the desired website in the translations dictionary
    Returns password, which is a string
    '''
    #for n in range(len(translations.keys())):
    password = translations.get(website, "The website doesn't exist.")   
    return password

def main():
    filename = input("Enter filename: ")
    text = read_file(filename)
    translations = reverse_shift_list(text)
    end = False
    while end == False:
        print("")
        website = input("Enter a website: ").lower()
        website = website.strip()
        password = search_for_website(website, translations)
        if password == "The website doesn't exist.":
            print(password)
        else:   # The website does exist and has been located.
            print(f"Password for {website} is '{password}'.")

        print("")
        choice = input("Get another password?: (y/n): ")
        if choice == 'n':
            end = True
            print("Goodbye!")
main()