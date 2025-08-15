# Morse code dictionary (dot and dash to letters)
morse_dict = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H',
    '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P',
    '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X',
    '-.--': 'Y', '--..': 'Z', '-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4',
    '.....': '5', '-....': '6', '--...': '7', '---..': '8', '----.': '9', '/': ' '  # Adding space for word separation
}

# Function to convert a binary string (1s and 0s) to Morse code
def binary_to_morse(binary_string):
    morse = ''
    i = 0
    while i < len(binary_string):
        if binary_string[i] == '1':
            morse += '.'  # dot for 1
            i += 1
        elif binary_string[i] == '0':
            morse += '-'  # dash for 0
            i += 1
        elif binary_string[i] == ' ':
            morse += ' '  # space separates letters
            i += 1
        else:
            i += 1  # skip any invalid characters

    return morse.strip()

# Function to convert Morse code to English text
def morse_to_text(morse_code):
    morse_code = morse_code.strip()
    words = morse_code.split(' / ')  # Morse words are separated by " / "
    translated_text = ''

    for word in words:
        letters = word.split()  # Split Morse symbols (dot-dash) by spaces
        for letter in letters:
            if letter in morse_dict:
                translated_text += morse_dict[letter]
        # Ignore invalid Morse Code, don't add anything
        translated_text += ' '  # Separate words with space

    return translated_text.strip()

# Function to convert text to Morse code
def text_to_morse(text):
    text = text.upper()
    morse_code = ''
    for char in text:
        if char == ' ':
            morse_code += '/ '  # Separate words with '/'
        elif char in morse_dict.values():
            # Find the Morse code for the character and add it
            for k, v in morse_dict.items():
                if v == char:
                    morse_code += k + ' '
                    break
    return morse_code.strip()

# Function to convert Morse code to binary (1 for dot, 0 for dash)
def morse_to_binary(morse_code):
    binary_code = ''
    for char in morse_code:
        if char == '.':
            binary_code += '1'
        elif char == '-':
            binary_code += '0'
        elif char == ' ':
            binary_code += ' '  # Space between letters
        elif char == '/':
            binary_code += ' / '  # Separation between words
    return binary_code.strip()

# Function to convert text to binary (text -> Morse -> binary)
def text_to_binary(text):
    morse_code = text_to_morse(text)
    return morse_to_binary(morse_code)

def is_valid_binary(binary_string):
    # Only 0, 1, space, and / are allowed
    return all(c in {'0', '1', ' ', '/'} for c in binary_string)

def is_valid_morse(morse_code):
    # Only '.', '-', ' ', and '/' are allowed
    return all(c in {'.', '-', ' ', '/'} for c in morse_code)

def is_probably_binary(s):
    return all(c in {'0', '1', ' ', '/'} for c in s) and any(c in {'0', '1'} for c in s)

def is_probably_morse(s):
    return all(c in {'.', '-', ' ', '/'} for c in s) and any(c in {'.', '-'} for c in s)

# Main function that handles the logic based on user input
def main(user_input):
    user_input = user_input.strip()
    
    print("Choose option (3,4 for text):")
    print("1. Convert Binary Only to Morse")
    print("2. Convert Binary Only to Text")
    print("3. Convert Text to Morse")
    print("4. Convert Text to Binary")
    print("5. Convert Morse (. or -) to Text")
    print("6. Convert Morse (. or -) to Binary")
    
    # The user selects which operation to perform
    choice = input("Enter 1, 2, 3, 4, 5 or 6: ").strip()

    try:
        # Converting choice to an integer
        choice = int(choice)

        # Option 1: Convert Binary to Morse
        if choice == 1:
            binary_string = user_input
            if not is_valid_binary(binary_string):
                print("Error: unvalid binary input.")
                return f"{user_input}"
            morse_code = binary_to_morse(binary_string)
            return f"{morse_code}"
        
        # Option 2: Convert Binary to Text
        elif choice == 2:
            binary_string = user_input
            if not is_valid_binary(binary_string):
                print("Error: unvalid binary input.")
                return f"{user_input}"
            morse_code = binary_to_morse(binary_string)
            english_text = morse_to_text(morse_code)
            return f"{english_text}"
        
        # Option 3: Convert Text to Morse
        elif choice == 3:
            text = user_input
            if is_probably_binary(text):
                print("Error: input appears to be binary, not plain text.")
                return f"{user_input}"
            if is_probably_morse(text):
                print("Error: input appears to be Morse code, not plain text.")
                return f"{user_input}"
            morse_code = text_to_morse(text)
            return f"{morse_code}"
        
        # Option 4: Convert Text to Binary
        elif choice == 4:
            text = user_input
            if is_probably_binary(text):
                print("Error: input appears to be binary, not plain text.")
                return f"{user_input}"
            if is_probably_morse(text):
                print("Error: input appears to be Morse code, not plain text.")
                return f"{user_input}"
            binary_code = text_to_binary(text)
            return f"{binary_code}"
        
        # Option 5: Convert Morse to Text
        elif choice == 5:
            morse_code = user_input
            if not is_valid_morse(morse_code):
                printf("Error: unvalid Morse input.")
                return f"{user_input}"                
            english_text = morse_to_text(morse_code)
            return f"{english_text}"
        
        # Option 6: Convert Morse to Binary
        elif choice == 6:
            morse_code = user_input
            if not is_valid_morse(morse_code):
                printf("Error: unvalid Morse input.")
                return f"{user_input}" 
            binary_code = morse_to_binary(morse_code)
            return f"{binary_code}"
        
        else:
            return "Invalid choice. Enter 1, 2, 3, 4, 5 or 6."
    
    except ValueError:
        return "Invalid input. Make sure to enter a number between 1 and 6."

# Added direct execution logic
if __name__ == "__main__":
    # Ask the user to enter input text
    user_input = input("Enter the text: ").strip()
    print(main(user_input))  # Call the main function and print

