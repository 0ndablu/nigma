def atbash_cipher(text):
    result = ""
    for char in text:
        if char.islower():
            result += chr(ord('z') - (ord(char) - ord('a')))
        elif char.isupper():
            result += chr(ord('Z') - (ord(char) - ord('A')))
        else:
            result += char  # Leave spaces, punctuation, etc.
    return result

def main(user_input):
    return atbash_cipher(user_input)

if __name__ == "__main__":
    text = input("Enter text to encrypt/decrypt with Atbash: ")
    result = atbash_cipher(text)
    print("Result:", result)
