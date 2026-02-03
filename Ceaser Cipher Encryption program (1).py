#this is a simple encryption/decryption program
#using the Ceaser Cipher algorithm


def encryption (text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


def decryption (ciphertext, shift):
    result = ""
    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result


text = input("Enter message: ")
shift = int(input("Enter shift value: "))

enc = encryption (text, shift)
dec = decryption (enc, shift)

print ("Encrypted text is as follows :", enc)
print ("Decrypted text is as follows :", dec)
