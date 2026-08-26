# Caesar Cipher — Prodigy InfoTech Cyber Security Internship

## Project Overview

This project was completed as **Task 1** of the Prodigy InfoTech Cyber Security Internship.

The project implements a Caesar Cipher in Python that can encrypt and decrypt text using a user-defined shift value.

## Objective

The objective of this project is to demonstrate the basic concept of substitution-based encryption and develop practical Python programming skills.

## Features

* Encrypt text using a Caesar Cipher
* Decrypt encrypted text
* User-defined shift values
* Supports uppercase and lowercase letters
* Preserves spaces
* Preserves numbers and punctuation
* Handles invalid menu selections
* Handles invalid shift input

## Technologies Used

* Python 3.14.7
* Python standard library

## How It Works

The Caesar Cipher shifts each letter in a message by a specified number of positions in the alphabet.

For example, using a shift of 3:

```text
A → D
B → E
C → F
...
X → A
Y → B
Z → C
```

For example:

```text
HELLO WORLD
```

with a shift of 3 becomes:

```text
KHOOR ZRUOG
```

Decryption reverses the process and returns the encrypted message to its original form.

The program uses Python's `ord()` and `chr()` functions to work with character values and uses modulo 26 to handle alphabet wraparound.

## How to Run

1. Make sure Python is installed.
2. Open a terminal in the project directory.
3. Run:

```bash
python caesar_cipher.py
```

4. Select an option from the menu:

```text
1. Encrypt
2. Decrypt
3. Exit
```

5. Enter the message and shift value when prompted.

## Testing

The program was tested using:

* Uppercase text
* Lowercase text
* Spaces
* Numbers
* Punctuation
* Alphabet wraparound
* Invalid menu selections
* Invalid shift values

Example encryption test:

```text
Input:
HELLO WORLD

Shift:
3

Output:
KHOOR ZRUOG
```

Example decryption test:

```text
Input:
KHOOR ZRUOG

Shift:
3

Output:
HELLO WORLD
```

## Security Concepts

This project demonstrates the basic concept of encryption and decryption using a substitution cipher.

The Caesar Cipher is useful for understanding fundamental cryptographic concepts, but it is **not considered secure for protecting sensitive information** because it has a very small key space and can be easily broken.

## Limitations

* The Caesar Cipher provides weak security.
* There are only 26 possible basic shift values.
* It should not be used to protect passwords, confidential information, or real-world sensitive data.
* The project is intended for educational purposes.

## Future Improvements

Potential improvements include:

* Adding a graphical user interface
* Supporting file encryption and decryption
* Adding automated tests
* Improving input validation
* Allowing the user to select different cipher techniques

## Author

**Yibanathi Ngxitho**

Cyber Security Intern — Prodigy InfoTech

## Internship

**Prodigy InfoTech Cyber Security Internship — Task 1**
