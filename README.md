# 🔐 PhantomKey

> A secure, privacy-focused password manager built with **Python** and **CustomTkinter**.
> PhantomKey encrypts credentials locally and is designed to evolve into a **centralized multi-device encrypted vault system**.

---

# 🚀 Overview

PhantomKey is a desktop password manager focused on **security, modular architecture, and user control over encryption keys**.

The project started as a **local encrypted vault prototype (v1.0)** and is being developed step-by-step into a **distributed, multi-device password management system**.

Core goals of PhantomKey:

* 🔒 Secure password storage
* 🔐 Strong encryption architecture
* 🧠 Modular system design
* 🌐 Future multi-device synchronization
* 🎨 Clean modern UI

---

# ✨ Current Features

## 🔐 Master Password Authentication (v1.1)

PhantomKey now includes a **secure authentication layer**.

Features:

* Master password creation during first setup
* Login screen before vault access
* Password verification using **PBKDF2 key derivation**
* Salted password storage
* 480,000 PBKDF2 iterations (NIST recommended)

This prevents unauthorized users from accessing the vault.

---

## 🔐 Encrypted Password Vault

Credentials are stored securely using encryption.

* Encryption algorithm: **Fernet (AES-based symmetric encryption)**
* Encrypted data stored in `vault.json`
* Passwords decrypted only in memory when displayed

Plain-text password storage is **never used**.

---

## 🧰 Vault Management (CRUD)

The vault supports full credential management.

Users can:

* Add new credentials
* Edit existing credentials
* Delete stored entries
* Copy passwords to clipboard
* View vault entries in a scrollable interface

---

## 🔑 Secure Password Generator

Built-in password generator using Python’s **secrets module**.

Features:

* Adjustable password length
* Include/exclude numbers
* Include/exclude symbols
* Cryptographically secure randomness
* One-click password copy

---

## 🎨 Custom Dark Themes

PhantomKey includes multiple UI themes:

* Obsidian
* Venom
* Midnight
* Crimson

Theme selection is saved locally.

---

# 🏗 Project Architecture

PhantomKey follows a **modular layered architecture**.

```
PhantomKey/
│
├── main.py           # Application UI and navigation
├── auth.py           # Master password setup and verification
├── crypto_utils.py   # Encryption / decryption logic
├── database.py       # Vault storage management
│
├── vault.json        # Encrypted credential storage (ignored by git)
├── master.key        # Master password metadata (ignored by git)
├── secret.key        # Vault encryption key (temporary)
├── config.json       # Theme configuration
│
└── README.md
```

---

# 🔐 Security Architecture

PhantomKey currently uses a **three-layer security design**.

## 1️⃣ Authentication Layer

Handled by `auth.py`.

* Master password creation
* PBKDF2 key derivation
* Salted password storage
* Secure password verification

---

## 2️⃣ Encryption Layer

Handled by `crypto_utils.py`.

Responsibilities:

* Encrypt vault passwords
* Decrypt vault entries when needed
* Manage encryption key

Encryption is implemented using the **cryptography** library.

---

## 3️⃣ Storage Layer

Handled by `database.py`.

Responsibilities:

* Load vault data
* Add entries
* Update entries
* Delete entries
* Save encrypted credentials

Data is currently stored in **JSON** for simplicity.

Future versions will migrate to **SQLite**.

---

# ⚙ Installation

## 1️⃣ Clone the Repository

```bash
git clone git@github.com:B1ackVenom/PhantomKey.git
cd PhantomKey
```

---

## 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install customtkinter cryptography
```

---

## 4️⃣ Run PhantomKey

```bash
python main.py
```

On first run:

1. Create a **master password**
2. Unlock the vault
3. Start storing credentials

---

# 📌 Version History

## v1.0 — Initial Prototype

Features:

* Encrypted local vault
* Password generator
* Custom themes
* Full CRUD password management

---

## v1.1 — Authentication System

New features:

* Master password authentication
* PBKDF2 key derivation
* Login and setup screens
* Vault access protection

---

# 🧠 Future Roadmap

PhantomKey is being developed toward a **secure centralized password vault system**.

Planned upgrades include:

### v1.2

* Encryption key derived from master password
* Remove static `secret.key`
* Improved vault security model

### v1.3

* SQLite encrypted vault database
* Session auto-lock
* Vault search functionality

### v2.0

* Client-server architecture
* Secure encrypted vault synchronization

### v2.1

* Multi-device vault access
* Device authentication

### v3.0

* Mobile companion app
* Browser auto-fill extension
* Password health analysis

---

# 🧪 Educational Purpose

PhantomKey is primarily developed to explore:

* Applied cryptography
* Secure key derivation
* Password manager architecture
* Client-server security models
* Modular Python application design

The project is intended for **learning and experimentation**.

---

# 👤 Author

**Shreyas Patil**
GitHub: https://github.com/B1ackVenom

Cyber-focused developer building secure tools and systems.

---

# ⚠ Disclaimer

PhantomKey is currently a **development-stage project**.

It is not yet intended to replace professional password managers such as Bitwarden or 1Password.

Always use audited security software for critical production use.

---

# ⭐ Support

If you find PhantomKey interesting:

* ⭐ Star the repository
* 🐛 Report issues
* 💡 Suggest improvements

Feedback is always appreciated.

