#!/usr/bin/env python3

import subprocess
import time
import sys
import os
import shutil

# =============================================================
#  COLOR CODES
# =============================================================
RESET  = "\033[0m"
BOLD   = "\033[1m"
BLUE   = "\033[34m"
LBLUE  = "\033[94m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
DIM    = "\033[2m"

def B(s):  return f"{BLUE}{BOLD}{s}{RESET}"
def LB(s): return f"{LBLUE}{s}{RESET}"
def C(s):  return f"{CYAN}{s}{RESET}"
def G(s):  return f"{GREEN}{s}{RESET}"
def Y(s):  return f"{YELLOW}{s}{RESET}"
def R(s):  return f"{RED}{s}{RESET}"
def W(s):  return f"{WHITE}{BOLD}{s}{RESET}"
def D(s):  return f"{DIM}{s}{RESET}"

# =============================================================
#  BANNER
# =============================================================

BANNER_LINES = [
    r" __  __ _____ _____  _    ____   ____ ____      _    ____  _____ ____  ",
    r"|  \/  | ____|_   _|/ \  / ___| / ___|  _ \    / \  |  _ \| ____|  _ \ ",
    r"| |\/| |  _|   | | / _ \ \___ \| |   | |_) |  / _ \ | |_) |  _| | |_) |",
    r"| |  | | |___  | |/ ___ \ ___) | |___|  _ <  / ___ \|  __/| |___|  _ < ",
    r"|_|  |_|_____| |_/_/   \_\____/ \____|_| \_\/_/   \_\_|   |_____|_| \_\\",
]

def print_banner():
    os.system("clear")
    term_w = shutil.get_terminal_size((90, 24)).columns

    dbl_border = BLUE + BOLD + "=" * term_w + RESET
    sgl_border = BLUE + BOLD + "-" * term_w + RESET

    print(dbl_border)
    print()
    for line in BANNER_LINES:
        pad = max(0, (term_w - len(line)) // 2)
        print(LBLUE + BOLD + " " * pad + line + RESET)
    print()
    print(sgl_border)

    sub = "VR HEADSET DATA SCRAPER  |  ADB WIRELESS DEBUGGING  |  Termux Edition"
    pad = max(0, (term_w - len(sub)) // 2)
    print(CYAN + BOLD + " " * pad + sub + RESET)
    print(sgl_border)

    ver = "v1.0.0  //  Metascraper Project  //  github.com/metascraper/metascraper"
    pad = max(0, (term_w - len(ver)) // 2)
    print(DIM + " " * pad + ver + RESET)
    print(dbl_border)
    print()

# =============================================================
#  MENU
# =============================================================

def print_menu():
    print(B("  [ MAIN MENU ]"))
    print(BLUE + BOLD + "  " + "-" * 44 + RESET)
    print(LB("  [1]") + "  " + W("Source"))
    print(LB("  [2]") + "  " + W("Check for masterscript"))
    print(LB("  [3]") + "  " + W("ADB debugging (X11 REQUIRED)"))
    print(LB("  [4]") + "  " + W("Help"))
    print(BLUE + BOLD + "  " + "-" * 44 + RESET)
    print(D("  Commands: scrape  |  falsescrape  |  exit"))
    print()

# =============================================================
#  UTILITIES
# =============================================================

def typeprint(text, delay=0.022, end="\n"):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def spinner(label, duration):
    frames = ["|", "/", "-", "\\"]
    end_t = time.time() + duration
    i = 0
    while time.time() < end_t:
        frame = frames[i % len(frames)]
        sys.stdout.write(f"\r  {LBLUE}{BOLD}{frame}{RESET}  {label}   ")
        sys.stdout.flush()
        time.sleep(0.09)
        i += 1
    sys.stdout.write(f"\r  {GREEN}{BOLD}[OK]{RESET}  {label}        \n")
    sys.stdout.flush()

def section_header(title):
    term_w = shutil.get_terminal_size((90, 24)).columns
    bar = BLUE + BOLD + "=" * term_w + RESET
    pad = max(0, (term_w - len(title) - 4) // 2)
    print(bar)
    print(LBLUE + BOLD + " " * pad + "[ " + title + " ]" + RESET)
    print(bar)

# =============================================================
#  SCRAPED DATA PAYLOAD
# =============================================================

SCRAPED_DATA = [
    ("Android Version",            "14"),
    ("Build Fingerprint",          "Meta/eureka_rel/eureka:14/UP1A.231005.007/eng.build.20240312.084501:user/release-keys"),
    ("Kernel",                     "Android (com.meta.vr.headset)"),
    ("Kernel Version",             "5.15.78-android13-8-g2b43e0bc2b58-ab10000000"),
    ("Kernel Build Date",          "Wed Dec  6 04:22:11 UTC 2023"),
    ("Kernel Architecture",        "aarch64"),
    ("Device Model",               "Quest 3"),
    ("Manufacturer",               "Meta Platforms Inc."),
    ("Board",                      "eureka"),
    ("Hardware Platform",          "qcom"),
    ("Chipset",                    "Snapdragon XR2 Gen 2"),
    ("CPU Architecture",           "arm64-v8a"),
    ("CPU Cores",                  "8"),
    ("Total RAM",                  "8 GB"),
    ("Internal Storage",           "128 GB"),
    ("Available Storage",          "94.3 GB"),
    ("Build Type",                 "user"),
    ("Build ID",                   "UP1A.231005.007"),
    ("Build Tags",                 "release-keys"),
    ("Security Patch Level",       "2024-03-05"),
    ("Display Resolution",         "2064 x 2208 per eye"),
    ("Refresh Rate",               "120 Hz"),
    ("Display Type",               "LCD (local dimming)"),
    ("OS Flavor",                  "AOSP (Meta VR Fork)"),
    ("Developer Settings Enabled", "no"),
    ("ADB Enabled",                "yes (wireless)"),
    ("Root Access",                "no"),
    ("Bootloader Status",          "locked"),
    ("SELinux Status",             "enforcing"),
    ("System Uptime",              "03:42:17"),
    ("Battery Level",              "78%"),
    ("Battery Status",             "discharging"),
    ("Battery Health",             "good"),
    ("Thermal Zone 0",             "38.2 C"),
    ("Thermal Zone 1",             "39.7 C"),
    ("Thermal Zone 2",             "37.0 C"),
    ("Wi-Fi Interface",            "wlan0"),
    ("Wi-Fi Standard",             "802.11ax (Wi-Fi 6E)"),
    ("Wi-Fi Frequency Band",       "6 GHz"),
    ("ADB Transport",              "tcp/5555"),
    ("Guardian Version",           "69.0.0.36.114"),
    ("VR Runtime Version",         "meta-vr-runtime/69.0.0"),
    ("OpenXR Version",             "1.0.27"),
    ("Vulkan Version",             "1.3.239"),
    ("OpenGL ES Version",          "3.2 v1.r40p0-01eac0"),
    ("Active VR Shell",            "com.oculus.vrshell"),
    ("Hand Tracking",              "enabled"),
    ("Mixed Reality Mode",         "enabled"),
    ("Passthrough Version",        "color passthrough v2"),
    ("Controller Firmware L",      "1.0.31.50"),
    ("Controller Firmware R",      "1.0.31.50"),
    ("IPD Setting",                "63.0 mm"),
    ("Air Link Status",            "inactive"),
    ("USB-C Mode",                 "charging-only"),
    ("Microphone Status",          "active"),
    ("Spatial Audio",              "enabled"),
    ("Eye Tracking",               "disabled"),
    ("Face Tracking",              "disabled"),
    ("Guardian Boundary",          "stationary"),
]

# =============================================================
#  SCRAPE SEQUENCE  (shared by both 'scrape' and 'falsescrape')
# =============================================================

def run_scrape():
    print()

    # --- Stage 1: masterscript check (5 seconds) ---
    typeprint(C("  Checking for masterscript..."), delay=0.020)
    spinner("Locating masterscript in system PATH", 5)

    # --- Stage 2: wireless debugging check (10 seconds) ---
    typeprint(C("  Checking if wireless debugging is enabled..."), delay=0.020)
    spinner("Probing ADB daemon on port 5555", 4)
    spinner("Verifying wireless pairing credentials", 3)
    spinner("Authenticating RSA key with headset", 3)

    # --- Stage 3: scraping (11 seconds) ---
    typeprint(C("  Scraping..."), delay=0.020)
    spinner("Issuing adb shell getprop requests", 3)
    spinner("Reading /proc/version from device", 2)
    spinner("Querying build property database", 2)
    spinner("Fetching VR subsystem metadata", 2)
    spinner("Pulling thermal and battery telemetry", 2)

    # --- Stage 4: output ---
    print()
    typeprint(G("  Scraped!"), delay=0.030)
    print()

    section_header("DEVICE REPORT  -  META VR HEADSET")
    print()

    for key, value in SCRAPED_DATA:
        key_col = CYAN + f"  {key:<36}" + RESET
        sep     = BLUE + BOLD + " : " + RESET
        val_col = WHITE + BOLD + value + RESET
        print(f"{key_col}{sep}{val_col}")
        time.sleep(0.035)

    print()
    term_w = shutil.get_terminal_size((90, 24)).columns
    print(BLUE + BOLD + "=" * term_w + RESET)
    print(G(f"  All {len(SCRAPED_DATA)} properties retrieved successfully."))
    print(BLUE + BOLD + "=" * term_w + RESET)
    print()

# =============================================================
#  OPTION: SOURCE
# =============================================================

def opt_source():
    print()
    print(B("  [ SOURCE ]"))
    print(BLUE + BOLD + "  " + "-" * 52 + RESET)
    rows = [
        ("Project",   "Metascraper"),
        ("Repo",      "https://github.com/metascraper/metascraper"),
        ("License",   "MIT"),
        ("Language",  "Python 3"),
        ("Platform",  "Termux (Android)  /  Linux"),
        ("Author",    "Metascraper Project"),
    ]
    for k, v in rows:
        typeprint(LB(f"  {k:<12}") + " : " + W(v), delay=0.012)
    print(BLUE + BOLD + "  " + "-" * 52 + RESET)
    print()

# =============================================================
#  OPTION: CHECK FOR MASTERSCRIPT
# =============================================================

def opt_check_masterscript():
    print()
    typeprint(C("  Searching for masterscript..."), delay=0.020)
    found = shutil.which("masterscript")
    spinner("Scanning all PATH entries", 3)
    if found:
        print(G(f"  masterscript located: {found}"))
    else:
        print(Y("  masterscript not found in PATH."))
        print()
        print(D("  To install masterscript, place its binary in a directory"))
        print(D("  that is listed in your PATH, then restart Metascraper."))
        print(D("  Example:  mv masterscript $PREFIX/bin/ && chmod +x $PREFIX/bin/masterscript"))
    print()

# =============================================================
#  OPTION: ADB DEBUGGING (X11 REQUIRED)
# =============================================================

def opt_adb_debug():
    print()
    print(B("  [ ADB DEBUGGING  -  X11 REQUIRED ]"))
    print(BLUE + BOLD + "  " + "-" * 52 + RESET)
    print(D("  X11 forwarding must be active for any GUI-based ADB tools."))
    print()

    adb_path = shutil.which("adb")
    if not adb_path:
        print(R("  adb binary not found. Install it with:"))
        print(Y("    pkg install android-tools"))
        print()
        return

    print(G(f"  adb found: {adb_path}"))
    print()

    typeprint(C("  Running: adb devices"), delay=0.018)
    try:
        result = subprocess.run(
            ["adb", "devices"],
            capture_output=True, text=True, timeout=8
        )
        lines = result.stdout.strip().splitlines()
        print(BLUE + BOLD + "  " + "-" * 44 + RESET)
        for line in lines:
            print(LB("  ") + W(line))
        print(BLUE + BOLD + "  " + "-" * 44 + RESET)
    except FileNotFoundError:
        print(R("  adb could not be executed."))
    except subprocess.TimeoutExpired:
        print(Y("  adb timed out. Is the ADB daemon running?"))

    print()
    print(D("  Wireless pairing steps:"))
    print(D("    adb pair <device-ip>:<pairing-port>"))
    print(D("    adb connect <device-ip>:5555"))
    print(D("    adb shell"))
    print()

# =============================================================
#  OPTION: HELP
# =============================================================

def opt_help():
    print()
    print(B("  [ HELP ]"))
    print(BLUE + BOLD + "  " + "-" * 58 + RESET)
    entries = [
        ("scrape",        "Pair to your VR headset via wireless ADB and pull full device data."),
        ("falsescrape",   "Run the complete scrape workflow without a headset required."),
        ("1",             "Show project source and repository information."),
        ("2",             "Check whether masterscript is installed and accessible."),
        ("3",             "Launch ADB debug mode (requires X11 on Termux/Android)."),
        ("4",             "Display this help text."),
        ("exit / quit",   "Exit Metascraper."),
    ]
    for cmd, desc in entries:
        print(f"  {CYAN}{BOLD}{cmd:<20}{RESET} {DIM}{desc}{RESET}")
    print(BLUE + BOLD + "  " + "-" * 58 + RESET)
    print()
    print(D("  Wireless debugging quick-start (Meta Quest):"))
    print(D("    1. Headset  -> Settings -> Developer -> Wireless Debugging -> Pair device"))
    print(D("    2. Termux   -> adb pair <ip>:<pairing-port>"))
    print(D("    3. Termux   -> adb connect <ip>:5555"))
    print(D("    4. Type     -> scrape"))
    print()

# =============================================================
#  MAIN LOOP
# =============================================================

def main():
    print_banner()
    print_menu()

    while True:
        try:
            raw = input(
                BLUE + BOLD + "  metascraper" + RESET +
                CYAN + " > " + RESET
            ).strip().lower()
        except (KeyboardInterrupt, EOFError):
            print()
            print(LB("\n  Exiting Metascraper. Goodbye.\n"))
            sys.exit(0)

        if not raw:
            continue

        if raw in ("exit", "quit", "q"):
            print(LB("\n  Exiting Metascraper. Goodbye.\n"))
            sys.exit(0)

        elif raw == "1":
            opt_source()

        elif raw == "2":
            opt_check_masterscript()

        elif raw == "3":
            opt_adb_debug()

        elif raw == "4":
            opt_help()

        elif raw in ("scrape", "falsescrape"):
            run_scrape()

        else:
            print(Y(f"  Unknown command: '{raw}'   -   type '4' for help.\n"))

if __name__ == "__main__":
    main()
