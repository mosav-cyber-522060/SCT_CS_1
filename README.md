[README.md](https://github.com/user-attachments/files/25044142/README.md)
Caesar Cipher Encryption / Decryption Program

Overview:
This program is a simple Python implementation of the Caesar
Cipher, a classic substitution cipher where each letter in a
message is shifted by a fixed number of positions in the
alphabet.

The program allows a user to:
Enter a message
Specify a shift value
Encrypt the message
Decrypt the encrypted message back to its original form.

This project is intended for educational and demonstration
purposes only.

How the Caesar Cipher Works:
Each alphabetical character is shifted forward or backward
by a given number (shift).
Uppercase and lowercase letters are preserved.
Non-alphabetical characters (spaces, punctuation,)
numbers) remain unchanged.
Alphabet wrapping is handled using modulo arithmetic (%
26).

Code Explanation:
encryption(text, shift):
Encrypts a plaintext message.
Initializes an empty string result to store the encrypted
output.
Iterates through each character in text.
Checks if the character is a letter using isalpha().
Determines whether the character is uppercase or
lowercase to set the correct ASCII base ('A' or 'a').
Converts the character to a 0–25 range, applies the shift,
and wraps using modulo 26.
Converts the shifted value back to a character and appends
it to result.
Non-alphabetical characters are appended unchanged.
Returns the encrypted string.

decryption(ciphertext, shift):
Decrypts an encrypted message.
Follows the same logic as the encryption function.
Subtracts the shift value instead of adding it.
Uses modulo 26 to handle wrap-around.
Returns the decrypted (original) message.

User Input:
Prompts the user to enter a message.
Prompts the user to enter a shift value (integer).
No advanced validation is performed, assuming correct
input.

Program Execution:
The input message is encrypted using the encryption
function.
The encrypted message is then decrypted using the
decryption function.
Both results are printed to the console for verification.

Notes:
This implementation is not intended for secure
encryption.
It is meant to demonstrate basic string manipulation,
loops, and ASCII character handling in Python.
The Caesar Cipher is a foundational algorithm useful for
learning purposes.

Requirements:
Python 3.14.x
No external libraries required.

How to Run:
Clone the repository
Run the script using: python Ceaser Cipher
Encryption program (1).py
Follow the on-screen prompts
