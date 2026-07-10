import json
import os
import re
import sys
import time
import shutil
import platform
import subprocess


class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[38;5;196m"
    RED2    = "\033[38;5;160m"
    RED3    = "\033[38;5;124m"
    ORANGE  = "\033[38;5;208m"
    YELLOW  = "\033[38;5;220m"
    GREEN   = "\033[38;5;46m"
    GREEN2  = "\033[38;5;34m"
    CYAN    = "\033[38;5;51m"
    CYAN2   = "\033[38;5;45m"
    BLUE    = "\033[38;5;33m"
    GREY    = "\033[38;5;240m"
    WHITE   = "\033[38;5;255m"
    MAGENTA = "\033[38;5;201m"


FONT = {
    'Z': ["█████", "   █ ", "  █  ", " █   ", "█████"],
    'E': ["█████", "█    ", "████ ", "█    ", "█████"],
    'R': ["████ ", "█   █", "████ ", "█ █  ", "█  █ "],
    'O': [" ███ ", "█   █", "█   █", "█   █", " ███ "],
    'I': ["█████", "  █  ", "  █  ", "  █  ", "█████"],
    'G': [" ████", "█    ", "█  ██", "█   █", " ████"],
    'H': ["█   █", "█   █", "█████", "█   █", "█   █"],
    'T': ["█████", "  █  ", "  █  ", "  █  ", "  █  "],
    ' ': ["   ", "   ", "   ", "   ", "   "],
}

GRADIENT = [C.RED3, C.RED2, C.RED, C.ORANGE, C.YELLOW]


def term_width(default=60):
    try:
        return shutil.get_terminal_size().columns
    except Exception:
        return default


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def render_banner_text(text):
    rows = []
    for r in range(5):
        rows.append("".join(FONT.get(ch, FONT[' '])[r] + " " for ch in text))
    return rows


def print_gradient_banner():
    rows = render_banner_text("ZERO EIGHT")
    for i, line in enumerate(rows):
        color = GRADIENT[i % len(GRADIENT)]
        print(color + C.BOLD + line + C.RESET)
    w = min(term_width(), 84)
    print(C.RED3 + "─" * w + C.RESET)
    sub = "OSINT PHONE NUMBER AREA & PROVIDER LOCATOR"
    print(C.CYAN + C.BOLD + sub.center(w) + C.RESET)
    print(C.GREY + "v2.1  |  Indonesian Prefix Intelligence Database".center(w) + C.RESET)
    print(C.RED3 + "─" * w + C.RESET)
    footer1 = C.WHITE + "Created by " + C.RED + C.BOLD + "Wanz Xploit" + C.RESET
    footer2 = C.WHITE + "GitHub: " + C.CYAN + C.BOLD + "wanzxploit" + C.RESET
    print(footer1.center(w + len(footer1) - len(strip_ansi(footer1))))
    print(footer2.center(w + len(footer2) - len(strip_ansi(footer2))))
    print(C.RED3 + "─" * w + C.RESET + "\n")


def spinner(text, duration=1.0, color=C.CYAN):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    end = time.time() + duration
    i = 0
    while time.time() < end:
        frame = frames[i % len(frames)]
        sys.stdout.write(f"\r{color}{frame}{C.RESET} {C.GREY}{text}{C.RESET}")
        sys.stdout.flush()
        time.sleep(0.06)
        i += 1
    sys.stdout.write("\r" + " " * (len(text) + 4) + "\r")
    sys.stdout.flush()


def progress_bar(text, steps=24, color=C.GREEN):
    sys.stdout.write(f"{C.GREY}{text}{C.RESET} ")
    sys.stdout.flush()
    print(f"{C.GREY}[{C.RESET}", end="")
    for _ in range(steps):
        sys.stdout.write(color + "█" + C.RESET)
        sys.stdout.flush()
        time.sleep(0.012)
    print(f"{C.GREY}]{C.RESET} {C.GREEN}100%{C.RESET}")


def strip_ansi(text):
    return re.sub(r"\033\[[0-9;]*m", "", text)


def detect_environment():
    if os.path.isdir("/data/data/com.termux"):
        return "termux"
    if platform.system() == "Linux":
        return "linux"
    return "other"


def run_install_script():
    env = detect_environment()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_name = None
    if env == "termux":
        script_name = "install-termux.sh"
    elif env == "linux":
        script_name = "install-linux.sh"

    if not script_name:
        return

    script_path = os.path.join(script_dir, script_name)
    if os.path.isfile(script_path):
        print(f"{C.CYAN}[*] Detected environment: {env}{C.RESET}")
        print(f"{C.CYAN}[*] Running {script_name} ...{C.RESET}\n")
        subprocess.run(["bash", script_path])
        print()


def find_json_path():
    candidates = [
        "log.json",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.json"),
    ]
    for c in candidates:
        if os.path.isfile(c):
            return c
    return None


def load_database(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


NUMBER_RE = re.compile(r"^(?:\+?62|0)?8[0-9]{6,13}$")


def normalize_number(raw):
    raw = raw.strip().replace(" ", "").replace("-", "")
    if not raw.isdigit() and not raw.startswith("+"):
        return None
    raw = raw.lstrip("+")
    if not NUMBER_RE.match(raw):
        return None

    if raw.startswith("62"):
        local = raw[2:]
    elif raw.startswith("0"):
        local = raw[1:]
    else:
        local = raw

    if not local.startswith("8"):
        return None
    return local


def search_prefix(local_digits, by_prefix, max_len=8, min_len=3):
    start_len = min(max_len, len(local_digits))
    for length in range(start_len, min_len - 1, -1):
        chunk = local_digits[:length]
        for cand in ("0" + chunk, chunk):
            if cand in by_prefix:
                return by_prefix[cand], cand
    return None, None


def box_line(content, width, color=C.CYAN):
    pad = width - len(strip_ansi(content)) - 2
    pad = max(pad, 0)
    print(f"{color}│{C.RESET} {content}{' ' * pad}{color}│{C.RESET}")


def print_result_box(number_input, entry, matched_prefix):
    w = min(term_width(), 70)
    print(f"{C.GREEN}╔{'═' * (w - 2)}╗{C.RESET}")
    box_line(f"{C.BOLD}{C.GREEN}TARGET LOCATED{C.RESET}", w, C.GREEN)
    print(f"{C.GREEN}╠{'═' * (w - 2)}╣{C.RESET}")
    box_line(f"{C.WHITE}Input Number     :{C.RESET} {C.CYAN}{number_input}{C.RESET}", w, C.GREEN)
    box_line(f"{C.WHITE}Matched Prefix   :{C.RESET} {C.YELLOW}{matched_prefix}{C.RESET}", w, C.GREEN)
    box_line(f"{C.WHITE}Provider         :{C.RESET} {C.MAGENTA}{entry['provider']}{C.RESET}", w, C.GREEN)
    box_line(f"{C.WHITE}Card Type        :{C.RESET} {C.CYAN2}{entry['jenis_kartu']}{C.RESET}", w, C.GREEN)
    box_line(f"{C.WHITE}Registered Area  :{C.RESET} {C.GREEN2}{C.BOLD}{entry['registrasi_area']}{C.RESET}", w, C.GREEN)
    print(f"{C.GREEN}╚{'═' * (w - 2)}╝{C.RESET}")


def print_not_found_box(number_input):
    w = min(term_width(), 70)
    print(f"{C.RED}╔{'═' * (w - 2)}╗{C.RESET}")
    box_line(f"{C.BOLD}{C.RED}LOCATION NOT FOUND{C.RESET}", w, C.RED)
    print(f"{C.RED}╠{'═' * (w - 2)}╣{C.RESET}")
    box_line(f"{C.WHITE}Input Number     :{C.RESET} {C.CYAN}{number_input}{C.RESET}", w, C.RED)
    box_line(f"{C.GREY}No matching prefix found in the database.{C.RESET}", w, C.RED)
    print(f"{C.RED}╚{'═' * (w - 2)}╝{C.RESET}")


def print_invalid_box(raw):
    w = min(term_width(), 70)
    print(f"{C.ORANGE}╔{'═' * (w - 2)}╗{C.RESET}")
    box_line(f"{C.BOLD}{C.ORANGE}INVALID FORMAT{C.RESET}", w, C.ORANGE)
    print(f"{C.ORANGE}╠{'═' * (w - 2)}╣{C.RESET}")
    box_line(f"{C.WHITE}Received Input   :{C.RESET} {raw}", w, C.ORANGE)
    box_line(f"{C.GREY}Use format 08xxxxxxxxx or 628xxxxxxxxx{C.RESET}", w, C.ORANGE)
    print(f"{C.ORANGE}╚{'═' * (w - 2)}╝{C.RESET}")


def main():
    clear()
    run_install_script()
    print_gradient_banner()

    json_path = find_json_path()
    if not json_path:
        print(f"{C.RED}{C.BOLD}[!] File 'log.json' not found.{C.RESET}")
        print(f"{C.GREY}    Place the JSON file in the same folder as this script.{C.RESET}")
        sys.exit(1)

    spinner(f"Loading database from {os.path.basename(json_path)} ...", duration=1.0, color=C.CYAN)
    try:
        db = load_database(json_path)
    except Exception as e:
        print(f"{C.RED}[!] Failed to read JSON: {e}{C.RESET}")
        sys.exit(1)

    by_prefix = db.get("lookup", {}).get("by_prefix", {})
    total_entries = db.get("metadata", {}).get("total_entries", len(by_prefix))
    progress_bar("Indexing prefix database", steps=28, color=C.GREEN)
    print(f"{C.GREEN}[✓]{C.RESET} {C.WHITE}{total_entries}{C.RESET} prefix entries ready.\n")

    w = min(term_width(), 84)

    while True:
        print(f"{C.CYAN}{'─' * w}{C.RESET}")
        raw = input(f"{C.BOLD}{C.YELLOW}[?] Enter phone number (08xxxx / 62xxxx, Ctrl+C to exit): {C.RESET}").strip()

        local_digits = normalize_number(raw)
        if not local_digits:
            print_invalid_box(raw)
            continue

        spinner("Analyzing number prefix...", duration=0.8, color=C.MAGENTA)
        entry_list, matched_prefix = search_prefix(local_digits, by_prefix)

        print()
        if entry_list:
            entry = entry_list[0]
            print_result_box(raw, entry, matched_prefix)
            if len(entry_list) > 1:
                print(f"{C.GREY}    (+{len(entry_list) - 1} additional entries with the same prefix){C.RESET}")
        else:
            print_not_found_box(raw)
        print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{C.RED}[*] Session terminated by user.{C.RESET}")
        print(f"{C.GREY}    Zero Eight OSINT by Wanz Xploit{C.RESET}\n")
        sys.exit(0)
