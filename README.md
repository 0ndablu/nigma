# nigma Cipher Tool

To unravel the secrets hidden in every chapter of *Ghost in the Wires*, I built
this playful little cipher suite designed to crack some of the puzzles. This
tool isn’t just one cipher — it’s a whole toolkit built around the principle of
iteration and packed with classics like Vigenère, Caesar, Atbash, Base64,
Columnar, and Morse. You can chain them together, passing the output from one
straight into the next, building your own path just like piecing together a
puzzle.

The magic behind the cipher toolkit is iterative decryption: start with a scrambled
message, run it through a cipher, then take the result and run it through
another. Keep going, and with a bit of cleverness, you might just uncover
something hidden beneath the surface, or make yourself late for dinner!

While it was made with *Ghost in the Wires* in mind, CipherTool is for anyone
curious about ciphers. The interface is simple, so you can jump in and start
experimenting.

So whether you're breaking secret messages, playing with historical ciphers, or
just love a good brain teaser, Enigma Emporium is your key to unlocking hidden
doors.

## Project Structure

```
CipherTool/
├── main.py
└── ciphers/
    ├── base64_cipher.py
    ├── columnar.py
    ├── caesar.py 
    ├── morse.py
    └── etc.
```

## Requirements

- Python 3.x

No external dependencies are required.

## Usage

1. **Clone or Download the Repository**

   ```bash
   git clone <repository-url>
   ```

2. **Run the Main Program**

   ```bash
   python ./main.py
   ```

3. **Follow the Prompts**

   - Select a cipher script from the list.
   - Enter the input text.
   - Follow the script-specific instructions (e.g., choose encode/decode, 
     enter a keyword, etc.).
   - You can chain multiple ciphers by passing the output to another script.
   - You can also run a single cypher from the ciphers folder. 

## Adding New Ciphers

To add a new cipher or encoding scheme:

1. Create a new Python file in the `ciphers/` folder.
2. Implement a `main(user_input)` function that handles the logic and user interaction.
3. The script will automatically appear in the main menu.

## Example

**Encrypting text with the Columnar cipher:**

1. Run `python3 main.py`
2. Select `columnar.py`
3. Enter your text.
4. Choose to encrypt or decrypt and provide a keyword.