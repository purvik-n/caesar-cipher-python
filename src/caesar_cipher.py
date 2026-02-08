"""
Caesar Cipher Implementation
============================

A beginner-friendly implementation of the Caesar Cipher algorithm in Python.
This project demonstrates basic string manipulation, user input handling,
and clean code structure.

Educational Purpose Only.
"""

import sys
import time

def print_banner():
    """Displays the project banner."""
    banner = r"""
   ______                            _____ _       __             
  / ____/___  ___  _________ ______ / ___/(_)___  / /_  ___  _____
 / /   / __ \/ _ \/ ___/ __ `/ ___/ \__ \/ / __ \/ __ \/ _ \/ ___/
/ /___/ /_/ /  __(__  ) /_/ / /    ___/ / / /_/ / / / /  __/ /    
\____/\__,_/\___/____/\__,_/_/    /____/_/ .___/_/ /_/\___/_/     
                                        /_/                       
    """
    print(banner)
    print("=" * 60)
    print("Welcome to the Caesar Cipher Tool!")
    print("Learn about encryption by shifting letters.")
    print("=" * 60)
    print()

def encrypt(text, shift):
    """
    Encrypts the given text using the Caesar Cipher algorithm.

    Args:
        text (str): The plain text message to encrypt.
        shift (int): The number of positions to shift each letter.

    Returns:
        str: The encrypted cipher text.
    """
    result = ""

    # Normalize the shift to be within 0-25
    # This handles large numbers and negative shifts correctly
    shift = shift % 26

    for char in text:
        # Check if the character is an uppercase letter
        if char.isupper():
            # Convert char to 0-25 range (A=0, B=1, etc.)
            char_code = ord(char) - ord('A')
            # Apply shift
            new_code = (char_code + shift) % 26
            # Convert back to character
            new_char = chr(new_code + ord('A'))
            result += new_char
        
        # Check if the character is a lowercase letter
        elif char.islower():
            # Convert char to 0-25 range (a=0, b=1, etc.)
            char_code = ord(char) - ord('a')
            # Apply shift
            new_code = (char_code + shift) % 26
            # Convert back to character
            new_char = chr(new_code + ord('a'))
            result += new_char
        
        else:
            # If it's not a letter (number, symbol, space), keep it unchanged
            result += char
            
    return result

def decrypt(text, shift):
    """
    Decrypts the given text using the Caesar Cipher algorithm.
    Decryption is simply encryption with the negative shift.

    Args:
        text (str): The cipher text to decrypt.
        shift (int): The original shift value used for encryption.

    Returns:
        str: The decrypted plain text.
    """
    # Decrypting is the same as encrypting with a negative shift
    return encrypt(text, -shift)

def get_valid_int(prompt):
    """
    Helper function to get a valid integer from the user.
    Continues to ask until a valid integer is provided.
    """
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number (e.g., 3, -5).")

def main():
    """Main program execution loop."""
    while True:
        # Clear screen for cleaner UI (optional, works on most terminals)
        print("\n" * 2) 
        print_banner()
        
        print("Please select an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        print()
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\n--- ENCRYPTION MODE ---")
            message = input("Enter the message to ENCRYPT: ")
            shift = get_valid_int("Enter the shift value (e.g., 3): ")
            
            encrypted_msg = encrypt(message, shift)
            
            print("\n" + "-" * 30)
            print(f"Original:  {message}")
            print(f"Shift:     {shift}")
            print(f"Result:    {encrypted_msg}")
            print("-" * 30)
            
        elif choice == '2':
            print("\n--- DECRYPTION MODE ---")
            message = input("Enter the message to DECRYPT: ")
            shift = get_valid_int("Enter the shift value (e.g., 3): ")
            
            decrypted_msg = decrypt(message, shift)
            
            print("\n" + "-" * 30)
            print(f"Cipher:    {message}")
            print(f"Shift:     {shift}")
            print(f"Result:    {decrypted_msg}")
            print("-" * 30)
            
        elif choice == '3':
            print("\nThank you for using the Caesar Cipher Tool. Goodbye!")
            sys.exit()
            
        else:
            print("\n[!] Invalid choice. Please try again.")

        # Pause before clearing screen/looping
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting...")
        sys.exit()
