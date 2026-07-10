# ZERO EIGHT

<div align="center">

```
███████╗ ███████╗ ██████╗   ██████╗      ███████╗ ██╗  ██████╗  ██╗  ██╗ ████████╗
╚══███╔╝ ██╔════╝ ██╔══██╗ ██╔═══██╗     ██╔════╝ ██║ ██╔════╝  ██║  ██║ ╚══██╔══╝
  ███╔╝  █████╗   ██████╔╝ ██║   ██║     █████╗   ██║ ██║  ███╗ ███████║    ██║
 ███╔╝   ██╔══╝   ██╔══██╗ ██║   ██║     ██╔══╝   ██║ ██║   ██║ ██╔══██║    ██║
███████╗ ███████╗ ██║  ██║ ╚██████╔╝     ███████╗ ██║ ╚██████╔╝ ██║  ██║    ██║
╚══════╝ ╚══════╝ ╚═╝  ╚═╝  ╚═════╝      ╚══════╝ ╚═╝  ╚═════╝  ╚═╝  ╚═╝    ╚═╝
```

**OSINT Phone Number Area & Provider Locator**

![Zero Eight Banner Preview](banner.png)

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Termux-black?logo=linux)](#)
[![License](https://img.shields.io/badge/License-MIT-green)](#license)
[![Maintained](https://img.shields.io/badge/Maintained-Yes-brightgreen)](#)

</div>

---

## Overview

**Zero Eight** is a lightweight, dependency-free command-line tool for identifying the **registered provider** and **registration area** of Indonesian mobile phone numbers. It reads from a local prefix intelligence database (`log.json`) and applies a progressive digit-reduction algorithm to resolve a match — even when the exact full-length prefix isn't present in the dataset.

Built with a clean hacker-style terminal interface: gradient ASCII banner, animated spinners, indexed progress bars, and boxed result cards — all rendered with pure Python, no external dependencies required.

---

## Features

- 🔍 **Smart prefix resolution** — automatically reduces the number digit-by-digit until a match is found in the database, no manual formatting needed
- 📱 **Flexible input formats** — accepts `08xxxxxxxxx`, `628xxxxxxxxx`, `+628xxxxxxxxx`, or plain `8xxxxxxxxx`
- 🧠 **Zero-config lookup** — automatically tries prefixes both with and without the leading `0`, so the source JSON never needs to be modified
- 🎨 **Modern terminal UI** — gradient figlet-style banner, animated loading spinner, progress bar indexing, and bordered result cards
- ⚙️ **Auto environment detection** — detects whether it's running on Linux or Termux (Android) and runs the matching setup script automatically
- 🪶 **Zero external dependencies** — runs on pure Python standard library, ready to use on both desktop Linux and Termux out of the box
- 🔁 **Continuous scan mode** — keep looking up numbers in a loop without restarting the tool

---

## How It Works

Given an input number, Zero Eight normalizes it into its local digit form (stripping `62` or the leading `0`), then searches the database using a **shrinking-window algorithm**:

```
Input:           081234567890
Normalized:      81234567890
Attempt 1:       081234567   (or 81234567)
Attempt 2:       08123456    (or 8123456)
Attempt 3:       0812345     (or 812345)
...continues shrinking until a match is found or the minimum prefix length is reached
```

This means the tool can resolve a valid area/provider match even if the database only stores shorter, more general prefixes — without requiring any changes to the JSON structure itself. If no match exists after exhausting all possible prefix lengths, the tool reports that the location could not be found.

> **Accuracy note:** Matches on a **6-digit prefix** (e.g. `081234`) are noticeably more reliable than matches on a **5-digit prefix** (e.g. `08123`). Shorter prefixes are more generic and are more likely to fall back to a broad default area (commonly Jakarta), while a 6-digit match tends to resolve to a more accurate, specific registration area. If precision matters for your use case, prefer results with longer matched prefixes.

---

## Requirements

- Python 3.8 or higher
- A Linux-based OS (Debian, Ubuntu, Kali, Arch, Fedora, etc.) **or** Termux on Android
- No pip packages required — 100% Python standard library

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/wanzxploit/zero-eight.git
cd zero-eight
```

### 2. Run the tool

Zero Eight automatically detects your environment on startup and runs the correct setup script for you:

- On **Linux**, it runs `install-linux.sh` (installs Python3 via `apt`, `dnf`, or `pacman` if missing)
- On **Termux (Android)**, it runs `install-termux.sh` (installs Python via `pkg`)

Simply launch the script:

```bash
python3 main.py
```

No manual dependency installation is required — the tool bootstraps itself on first run.

### Manual setup (optional)

If you prefer to run the setup scripts yourself before launching:

```bash
# On Linux
chmod +x install-linux.sh && ./install-linux.sh

# On Termux
chmod +x install-termux.sh && ./install-termux.sh
```

---

## Preview

![Banner](banner.gif)

## Usage

Launch the tool:

```bash
# On Linux
python3 main.py

# On Termux
python main.py
```

You'll be prompted to enter a phone number:

```
[?] Enter phone number (08xxxx / 62xxxx, Ctrl+C to exit):
```

Enter a number in any of the supported formats:

```
08123456789
628123456789
+628123456789
```

The tool will analyze the prefix and return a result card containing:

| Field | Description |
|---|---|
| Input Number | The raw number you entered |
| Matched Prefix | The exact prefix matched in the database |
| Provider | The telecom operator (e.g. Telkomsel, XL Axiata, Indosat) |
| Card Type | The SIM card category associated with the prefix |
| Registered Area | The city/region the prefix is registered to |

If no match is found, a clearly marked **"Location Not Found"** card is displayed instead. Press **Ctrl+C** at any time to exit the session.

---

## Project Structure

```
zero-eight/
├── main.py               # Main application
├── log.json              # Phone prefix intelligence database
├── install-linux.sh      # Auto-installer for Linux environments
├── install-termux.sh     # Auto-installer for Termux (Android)
├── banner.png            # Terminal banner preview image
└── README.md             # Documentation
```

---

## Disclaimer

Zero Eight is intended strictly for **educational and OSINT research purposes**. The provider/area data is derived from publicly available Indonesian telecommunications numbering plan information, similar in nature to public area-code directories. This tool does not access, intercept, or expose any private, personal, or subscriber-identifiable data.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**Created by [Wanz Xploit](https://github.com/wanzxploit)**

⭐ If you find this tool useful, consider giving the repository a star!

</div>
