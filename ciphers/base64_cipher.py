import base64
def encode_base64(text):
    # Encode in base64
    return base64.b64encode(text.encode('utf-8')).decode('utf-8')

def decode_base64(encoded_text):
    try:
        # Decode from base64
        return base64.b64decode(encoded_text.encode('utf-8')).decode('utf-8')
    except Exception as e:
        return f"Error decoding: {e}"

def main(user_input):
    # Show options to the user to choose what to do with the text
    choice = input("Choose an option:\n1. Encode to Base64\n2. Decode from Base64\nEnter 1 or 2: ").strip()
    
    if choice == '1':
        # Encode the text in Base64 and return the result
        return encode_base64(user_input)
    elif choice == '2':
        # Decode the text from Base64 and return the result
        return decode_base64(user_input)
    else:
        print("Invalid choice. Please enter 1 or 2.")
        return None

if __name__ == "__main__":
    # The input that is passed to main (example: passed through another script)
    user_input = input("Enter the input text: ")  # Enter text to encode or decode
    output = main(user_input)  # Store the result of the main function

    # Print the output, if present
    if output is not None:
        print("Output:", output)