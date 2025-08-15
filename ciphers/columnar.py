import math
def create_order(key):
    # Assign a numeric position to each character in the key based on alphabetical order
    return sorted(range(len(key)), key=lambda k: key[k])

def encrypt_columnar(plaintext, key):
    order = create_order(key)
    num_cols = len(key)
    num_rows = math.ceil(len(plaintext) / num_cols)
    
    # Fill the grid row-wise
    grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    index = 0
    for r in range(num_rows):
        for c in range(num_cols):
            if index < len(plaintext):
                grid[r][c] = plaintext[index]
                index += 1

    # Read columns in order based on sorted key
    ciphertext = ''
    for c in order:
        for r in range(num_rows):
            if grid[r][c] != '':
                ciphertext += grid[r][c]
    return ciphertext

def decrypt_columnar(ciphertext, key):
    order = create_order(key)
    num_cols = len(key)
    num_rows = math.ceil(len(ciphertext) / num_cols)

    # Determine how many full columns we have
    total_cells = num_cols * num_rows
    empty_cells = total_cells - len(ciphertext)

    # Create a grid and fill it column-wise
    grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    index = 0
    col_lengths = [num_rows] * num_cols
    for i in sorted(order)[-empty_cells:]:
        col_lengths[i] -= 1

    for i in range(num_cols):
        col = order.index(i)
        for row in range(col_lengths[col]):
            grid[row][col] = ciphertext[index]
            index += 1

    # Read the grid row-wise
    plaintext = ''
    for row in grid:
        plaintext += ''.join(row)
    return plaintext

def main(user_input):
    # Ask whether to encrypt or decrypt
    choice = input("Encrypt or Decrypt? (e/d): ").lower()
    key = input("Enter the keyword: ").replace(" ", "")

    if choice == 'e':
        return encrypt_columnar(user_input, key)
    elif choice == 'd':
        return decrypt_columnar(user_input, key)
    else:
        return "Invalid option. Choose 'e' or 'd'."

if __name__ == "__main__":
    text = input("Enter the text: ").replace(" ", "")
    print("Output:", main(text))

