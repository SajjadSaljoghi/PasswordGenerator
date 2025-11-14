# 🔐 Password Generator

![Password Generator Screenshot](screenshot/image-3.png)
![Password Generator Screenshot](screenshot/image-1.png)
![Password Generator Screenshot](screenshot/image-2.png)



## 🧩 Overview

The **Password Generator** is a lightweight desktop application built with **Python (v3.12)** and **PySide6 (Qt for Python)**.
It generates secure and random passwords in different strength levels and automatically copies them to your clipboard.

---

## ✨ Features

* 🔠 Three password strength levels:

  * **Standard** → 8 characters (letters only)
  * **Extra** → 12 characters (letters + digits)
  * **Super** → 20 characters (letters + digits + symbols)
* 📋 Automatically copies generated password to clipboard
* 🖥️ Simple and modern **PySide6 GUI**
* 💬 Displays confirmation message after copying

---

## 🕹️ Usage

1. Select your preferred password strength (**Standard**, **Extra**, or **Super**)
2. Click the **Generate** button
3. The generated password will appear and be automatically copied to your clipboard

| Action      | Description                       |
| ----------- | --------------------------------- |
| Select Mode | Choose Standard / Extra / Super   |
| Generate    | Click to create a password        |
| Copy        | Password auto-copied to clipboard |

---

## 📦 Installation & Running

1. Install dependencies:

   ```bash
   pip install PySide6
   ```
2. Run the app:

   ```bash
   python main.py
   ```

---


## 🧭 Roadmap

* ⚙️ Adjustable password length (QSpinBox)
* 📋 Manual Copy button
* 🌙 Dark Mode UI
* 🧱 Cross-platform packaging (Windows & Linux)

---

## 👨‍💻 Author

Created with ❤️ by **Sajjad Saljoghi**
