# Secure Password Generator

A simple command-line password generator in Python that uses a cryptographically secure random source.

## Features

- Passwords of any length you choose
- Optional digits and optional special symbols
- Uses Python's `secrets` module (a cryptographically secure generator), not `random`
- Handles invalid length input

## Built with

- Python 3
- `secrets` and `string` from the standard library

## How to run

```bash
git clone https://github.com/Youssef-Mina/password-generator.git
cd password-generator
python password_generator.py
```

## Example

```
Do you want Digits? y/n y
Do you want symbols? y/n y
Enter Length of Password: 16

DIGITS✅
SYMBOLS✅

Your Password is a@7D!kP2#xL9$mQ1
```

## Why `secrets` and not `random`?

Python's `random` module is predictable: if an attacker learns a few outputs they can work out the rest. `secrets` draws from the operating system's secure random source, which is what you want for passwords, tokens and keys.

## Password strength

Strength comes mostly from length. A password built from N characters picked uniformly from a set of size S has about N × log2(S) bits of entropy. For example, 16 characters from letters, digits and symbols (about 94 characters) is roughly 16 × 6.55 ≈ 105 bits.

## Project structure

```
password-generator/
├── password_generator.py
└── README.md
```

## Roadmap

- Generate several passwords at once
- Validate the `y/n` answers
- Show an estimated strength (entropy) for each password
- Optionally save passwords to a file (with a warning that plain text is unsafe)

## Author

Youssef Mina, [GitHub](https://github.com/Youssef-Mina)
