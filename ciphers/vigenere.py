def vigenere_cipher(text, key, encrypt=True):
    result = ""
    key = key.lower()
    key_length = len(key)
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % key_length]) - ord('a')
            if not encrypt:
                shift = -shift

            if char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

            result += new_char
            key_index += 1  # Only increment key index on letters
        else:
            result += char  # Leave non-letter characters unchanged

    return result

def main(user_input):
    # they and the choice is in the main() function
    choice = input("Encrypt or Decrypt? (e/d): ").lower()
    key = input("Enter the keyword: ")

    if choice == 'e':
        return vigenere_cipher(user_input, key, encrypt=True)
    elif choice == 'd':
        return vigenere_cipher(user_input, key, encrypt=False)
    else:
        return "Invalid option. Please choose 'e' or 'd'."

if __name__ == "__main__":
    text = input("Enter the text: ")
    print("Output:", main(text))

