# 🌌 Pandora Dev Wiki

> A futuristic, cyberpunk-inspired developer knowledge base with local storage, neon UI, and real-time system insights.

---

## 🚀 Overview

**Pandora Dev Wiki** is a modern desktop application built with Python and PySide6.
It acts as a personal developer database where you can store, manage, and explore code snippets, dependencies, and categorized knowledge — all inside a visually striking cyberpunk interface.

---

## ✨ Features

### 🧠 Knowledge Management

* Create custom categories
* Store structured entries:

  * Name
  * Dependency
  * Code
* Full local persistence (JSON-based)

---

### 🎨 Cyberpunk UI

* Neon glow design (blue/cyan theme)
* Dark transparent panels
* Matrix rain animated background
* Clean multi-panel layout

---

### 🧩 Layout Structure

* 📂 **Left Sidebar**

  * Category management
  * Dynamic category creation

* 📊 **Center Panel**

  * Output viewer (full entry display)
  * Input fields for new entries

* 📋 **Entry List**

  * Displays all entries per category

* 🖥 **Right Sidebar**

  * System monitoring:

    * Time + timezone
    * Local IP
    * Public IP
    * RAM usage
    * Disk usage

---

### ⚙️ System Features

* Real-time system info updates
* Local data storage (`data.json`)
* Lightweight and fast
* Offline capable

---

## 🛠️ Tech Stack

* Python 3.11+
* PySide6 (Qt for Python)
* psutil (system monitoring)
* requests (IP fetching)

---

## 📦 Installation

```bash
git clone https://github.com/YOURNAME/pandora-dev-wiki.git
cd pandora-dev-wiki

python -m venv venv
venv\Scripts\activate

pip install PySide6 psutil requests
```

---

## ▶️ Run

```bash
python main.py
```

---

## 📦 Build EXE

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole main.py
```

---

## 💾 Data Storage

All data is stored locally in:

```plaintext
data.json
```

Structure:

```json
{
  "Category": [
    {
      "name": "Example",
      "dependency": "None",
      "code": "print('Hello World')"
    }
  ]
}
```

---

## ⚠️ Notes

* Designed for local use
* No external database required
* No cloud sync (by design)
* Fully transparent data handling

---

## 🧠 Philosophy

Pandora Dev Wiki is not just a tool.

It is a **digital memory system** —
where knowledge is not stored… but **illuminated**.

---

## 📄 License

MIT License

---

## 🤝 Contributing

Pull requests are welcome.
For major changes, please open an issue first.

---

## 🌌 Final Thought

> "Every line of code you store here becomes a fragment of a larger mind."

Welcome to Pandora.