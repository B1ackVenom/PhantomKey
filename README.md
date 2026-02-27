# 🔐 PhantomKey

> A secure, local-first password manager built with **CustomTkinter** and Python.
> Featuring encrypted vault storage, a powerful password generator, and custom dark themes.

---

## 🚀 Overview

PhantomKey is a desktop password manager designed with a focus on:

* 🔒 Local encryption
* 🧠 Clean modular architecture
* 🎨 Modern dark UI
* 🛠 Full CRUD vault functionality
* ⚡ Secure password generation

It is built entirely in Python using:

* `customtkinter` for modern GUI
* `cryptography (Fernet)` for encryption
* JSON-based local storage
* Modular file structure

---

## ✨ Features

### 🔐 Encrypted Vault

* Passwords encrypted using **Fernet symmetric encryption**
* Stored securely in `vault.json`
* Decrypted only when displayed in UI

### 🧰 Full Vault Management

* Add new credentials
* Edit existing entries
* Delete entries
* Copy passwords instantly
* Scrollable vault UI

### 🔑 Password Generator

* Adjustable length (6–32 characters)
* Optional numbers inclusion
* Optional symbols inclusion
* Secure random generation using `secrets`
* One-click copy

### 🎨 Custom Themes

* Obsidian
* Venom
* Midnight
* Crimson

Theme preference is persisted locally.

---

## 🏗 Project Structure

```
PhantomKey/
│
├── main.py           # UI + Application logic
├── crypto_utils.py   # Encryption / Decryption logic
├── database.py       # Vault storage management
├── vault.json        # Encrypted credentials (ignored in git)
├── secret.key        # Encryption key (ignored in git)
└── config.json       # Theme config (ignored in git)
```

---

## 🔐 Security Architecture

PhantomKey uses a layered architecture:

### Encryption Layer

* Fernet symmetric encryption
* Local key generation (`secret.key`)
* Passwords never stored in plain text

### Storage Layer

* JSON-based encrypted storage
* Modular separation from UI

### UI Layer

* Handles display and user interaction only
* Decrypts credentials dynamically when needed

---

## ⚙ Installation

### 1️⃣ Clone the Repository

```bash
git clone git@github.com:B1ackVenom/PhantomKey.git
cd PhantomKey
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install customtkinter cryptography
```

### 4️⃣ Run Application

```bash
python main.py
```

---

## 🧠 Technologies Used

* Python 3
* CustomTkinter
* Cryptography (Fernet)
* JSON
* Git (Version Control)

---

## 📌 Versioning

### v1.0

* Encrypted local vault
* Password generator
* Custom themes
* Full CRUD operations

Future planned upgrades:

* 🔐 Master password authentication
* 🔎 Vault search feature
* 👁 Show/Hide password toggle
* ☁ Optional encrypted backup export

---

## 👤 Author

**B1ackVenom**
Cyber-focused developer building secure desktop tools.
Note:-DO consider Giving Feedback for this tool. ThankYou :)
---

## ⚠ Disclaimer

PhantomKey is a local desktop project intended for educational and development purposes.
Always use trusted and audited solutions for production-grade password management.


