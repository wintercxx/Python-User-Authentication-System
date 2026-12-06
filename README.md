# Python User Authentication System

# Overview
A simple command line user authentication system built with Python. This project demonstrates basic authentication, password hashing, credential validation, and file handling.

# Features
- User registration and sign-in
- SHA-256 password hashing
- Duplicate UserID detection
- Credential validation
- Local credential storage
- Interactive command-line menu

# Technologies Used
- Python 3
- "os" — File existence verification
- "hashlib" — Password hashing
- Text file storage

# How It Works
Users can create an account by entering a UserID and password. The password is hashed before being stored in a local "user.txt" file. During sign-in, the entered credentials are compared against the stored credentials to verify the user.

# Purpose
This is a simple project created to develop my practical knowledge of Python programming, authentication systems, and cybersecurity fundamentals. There are more improvements that could be added to this project like password strength requirements, limited login attempts, salted password hashing, etc.

# Disclaimer
This project is intended for educational purposes. SHA-256 alone is not recommended for production password storage.
