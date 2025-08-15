# main.py
# This script dynamically loads and executes cipher modules from the "ciphers" subfolder.

import importlib
import os

def load_module(script_name):
    script_path = os.path.join("ciphers", script_name)
    spec = importlib.util.spec_from_file_location(script_name, script_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

# Function to execute a module, passing it the input
def execute_module(module, user_input):
    if hasattr(module, 'main'):
        return module.main(user_input)
    return None

# Function to list files in the "ciphers" subfolder
def list_scripts(directory):
    return [f for f in os.listdir(directory) if f.endswith(".py")]

def main():
    directory = 'ciphers' # Directory containing cipher scripts
    scripts = list_scripts(directory)

    print("Choose a cipher to run:")
    for i, script in enumerate(scripts):
        print(f"{i + 1}. {script}")

    choice = int(input("Enter the number of the cipher to run: ")) - 1
    script_name = scripts[choice]
    
    print(f"Selected: {script_name}")
    module = load_module(script_name)

    user_input = input("Enter the input text to encrypt/decrypt: ")

    output = execute_module(module, user_input)
    print(f"Output: {output}")

    while True:
        another = input("Do you want to pass the output to another cipher? (y/n): ").strip().lower()
        if another == 'y':
            print("\nSelect another cipher:")
            for i, script in enumerate(scripts):
                print(f"{i + 1}. {script}")
            choice = int(input("Enter the number to run: ")) - 1
            script_name = scripts[choice]
            print(f"Selected: {script_name}")
            module = load_module(script_name)

            output = execute_module(module, output)
            print(f"Output: {output}")
        elif another == 'n':
            delete = input("Do you want to delete __pycache__ files before exiting? (y/n): ").strip().lower()
            if delete == 'y':
                import shutil
                deleted = False
                for root, dirs, files in os.walk(".", topdown=False):
                    for d in dirs:
                        if d == "__pycache__":
                            shutil.rmtree(os.path.join(root, d))
                            deleted = True
                if deleted:
                    print("__pycache__ directories deleted.")
                else:
                    print("No __pycache__ directories found.")
            print("Goodbye!")
            break
        else:
            print("Invalid command, please type 'y' or 'n'.")

if __name__ == "__main__":
    print("Welcome to the nigma cipher tool!")
    main()