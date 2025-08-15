def reverse_text(text):
    return text[::-1]
    
def main(user_input):
    return reverse_text(user_input)

if __name__ == "__main__":
    text = input("Enter the text to reverse: ")
    reversed_text = reverse_text(text)
    print("Reversed text:", reversed_text)
