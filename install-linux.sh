#!/bin/bash

echo "[*] Checking Python3 on Linux..."

if command -v python3 >/dev/null 2>&1; then
    echo "[+] Python3 is already installed."
else
    echo "[!] Python3 not found, installing..."
    if command -v apt >/dev/null 2>&1; then
        sudo apt update -y
        sudo apt install -y python3
    elif command -v pacman >/dev/null 2>&1; then
        sudo pacman -Sy --noconfirm python
    elif command -v dnf >/dev/null 2>&1; then
        sudo dnf install -y python3
    else
        echo "[!] Unsupported package manager. Please install Python3 manually."
    fi
fi

echo "[+] Environment ready."
clear
