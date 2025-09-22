# Pwned Password Checker

This is a Python script that checks whether your passwords have been compromised in known data breaches using the [Have I Been Pwned](https://haveibeenpwned.com/) API.

The script uses the k-anonymity model provided by the API, meaning your full password is never sent over the internet — only a partial hash is used for the lookup, keeping your password secure.

---

## Features

- Checks multiple passwords at once.
- Uses SHA-1 hashing and the k-anonymity API.
- Reports how many times each password has been exposed.
- Safe to use — your full password is never sent to the API.

---

## Installation

1. Clone the repository:

```bash
https://github.com/Benonking/passwordChecker.git
```

## Usage
Run the script from the command line and pass passwords as arguments:
```commandline
python main.py 'example_password'
```
## Output
```commandline
example_password was found 5 times
```