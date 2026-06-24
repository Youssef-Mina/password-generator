# Secure Password Generator

A simple and secure password generator written in Python.

## Features

- Generate passwords of custom length.
- Optionally include digits.
- Optionally include special symbols.
- Uses Python's `secrets` module for cryptographically secure password generation.
- Handles invalid password length input.

## Technologies Used

- Python 3
- `secrets` module
- `string` module

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/Youssef-Mina/password-generator.git
```

2. Navigate to the project directory:

```bash
cd password-generator
```

3. Run the program:

```bash
python password_generator.py
```

## Example Usage

```text
Do you want Digits? y/n y
Do you want symbols? y/n y
Enter Length of Password: 16

DIGITS✅
SYMBOLS✅

Your Password is: a@7D!kP2#xL9$mQ1
```

## Project Structure

```text
password-generator/
│
├── password_generator.py
└── README.md
```

## Future Improvements

- Allow generating multiple passwords at once.
- Validate `y/n` user input.
- Add password strength analysis.
- Save generated passwords to a file.

## Author

**Youssef Mina**

GitHub: https://github.com/Youssef-Mina