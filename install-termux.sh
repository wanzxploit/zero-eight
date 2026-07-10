#!/data/data/com.termux/files/usr/bin/bash

echo "[*] Checking Python on Termux..."

if command -v python >/dev/null 2>&1 || command -v python3 >/dev/null 2>&1; then
    echo "[+] Python is already installed."
else
    echo "[!] Python not found, installing..."
    pkg update -y
    pkg install -y python
fi

echo "[+] Environment ready."
clear
