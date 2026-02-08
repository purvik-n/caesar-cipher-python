# Caesar Cipher - Python CLI Tool

![Status](https://img.shields.io/badge/Status-Complete-green.svg)
![Python](https://img.shields.io/badge/Python-3-blue.svg)

A clean, beginner-friendly implementation of the **Caesar Cipher** algorithm in Python. This project features a polished Command Line Interface (CLI) and is designed for educational purposes to demonstrate basic encryption concepts.

## 📌 Project Overview

The Caesar Cipher is one of the simplest and most widely known encryption techniques. It is a type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions down the alphabet.

This project implements:
- **Encryption**: Shifting letters forward.
- **Decryption**: Shifting letters backward to recover the message.
- **Case Preservation**: Uppercase remains uppercase, lowercase remains lowercase.
- **Input Validation**: Robust handling of user input.

## 🚀 Features

- 🖥️ **Terminal UI**: Clean ASCII banners and menus.
- 🔒 **Secure Output**: Clear distinction between original and processed text.
- 🛠️ **No Dependencies**: Runs on standard Python 3.
- ✨ **Robust Logic**: Handles wrapping (z -> a) and non-alphabetic characters (numbers, symbols ignored).

## 📖 How It Works

Imagine a shift of 3:
- Plain:  `A B C D E`
- Cipher: `D E F G H`

If you encrypt "HELLO" with a shift of 3:
- H -> K
- E -> H
- L -> O
- L -> O
- O -> R
Result: **KHOOR**

## 📦 Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/purvik-n/caesar-cipher-python.git
    cd caesar-cipher-python
    ```

2.  **Run the program:**
    ```bash
    python src/caesar_cipher.py
    ```

3.  **Follow the on-screen instructions:**
    - Choose **1** to Encrypt.
    - Choose **2** to Decrypt.
    - Enter your message and the shift value.

## 📸 Screenshots

![Demo Screenshot](assets/screenshots/demo.png)
*(Placeholder path - run the tool to see it in action!)*

## ⚠️ Educational & Ethical Disclaimer

This tool is created strictly for **educational purposes**. The Caesar Cipher is **not secure** by modern standards and can be easily cracked.

- **DO NOT** use this to secure sensitive data (passwords, credit cards, personal info).
- **DO NOT** use this code for any malicious intent.
- Always follow ethical coding guidelines.

## 📄 License

This project is open-source and free to use for learning.

---
*Created with ❤️ by a Python Enthusiast*
