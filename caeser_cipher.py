"""
Caesar Cipher
Prodigy InfoTech Cyber Security Internship - Task 1

A simple program that encrypts and decrypts text using
the Caesar Cipher technique.
"""


def caesar_cipher(text, shift, mode):
    """Encrypt or decrypt a message using a Caesar Cipher."""

    result = ""

    for char in text:
        if char.isalpha():
            start = ord("A") if char.isupper() else ord("a")

            if mode == "encrypt":
                shifted_char = chr(
                    (ord(char) - start + shift) % 26 + start
                )

            else:
                shifted_char = chr(
                    (ord(char) - start - shift) % 26 + start
                )

            result += shifted_char

        else:
            # Keep spaces, numbers, and punctuation unchanged.
            result += char

    return result


def main():
    """Run the Caesar Cipher user interface."""

    while True:
        print("\n=== Caesar Cipher ===")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "3":
            print("Goodbye!")
            break

        if choice not in ["1", "2"]:
            print("Invalid choice. Please try again.")
            continue

        message = input("Enter your message: ")

        try:
            shift = int(input("Enter the shift value: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == "1":
            result = caesar_cipher(message, shift, "encrypt")
            print("Encrypted message:", result)

        elif choice == "2":
            result = caesar_cipher(message, shift, "decrypt")
            print("Decrypted message:", result)


if __name__ == "__main__":
    main()
