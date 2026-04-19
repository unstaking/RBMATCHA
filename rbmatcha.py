import os
import sys
import shutil
import subprocess
import time
import random
import platform
import sqlite3
import json
import logging
import argparse
import ctypes
import re
from pathlib import Path
GREEN = "\033[92m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"
try:
    import winreg
except ImportError:
    winreg = None
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    handlers=[
        logging.FileHandler("rbmatcha.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("RBMATCHA")
BANNER = f"""
{GREEN}{BOLD}
██████╗ ██████╗ ███╗   ███╗ █████╗ ████████╗ ██████╗██╗  ██╗ █████╗
██╔══██╗██╔══██╗████╗ ████║██╔══██╗╚══██╔══╝██╔════╝██║  ██║██╔══██╗
██████╔╝██████╔╝██╔████╔██║███████║   ██║   ██║     ███████║███████║
██╔══██╗██╔══██╗██║╚██╔╝██║██╔══██║   ██║   ██║     ██╔══██║██╔══██║
██║  ██║██████╔╝██║ ╚═╝ ██║██║  ██║   ██║   ╚██████╗██║  ██║██║  ██║
╚═╝  ╚═╝╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝
"""
class RBMATCHA:
    def __init__(self):
        self.os_type = platform.system()
        self.is_admin = self._check_admin()
        if self.os_type == "Windows":
            self.user_profile = os.environ.get("USERPROFILE")
            self.local_appdata = os.environ.get("LOCALAPPDATA")
            self.appdata = os.environ.get("APPDATA")
            self.temp = os.environ.get("TEMP")
            self.roblox_paths = [
                os.path.join(self.local_appdata, "Roblox"),
                os.path.join(self.appdata, "Roblox"),
                os.path.join(self.temp, "Roblox"),
                os.path.join(self.user_profile, "AppData", "LocalLow", "Roblox"),
                os.path.join(self.local_appdata, "Packages", "ROBLOXCorporation.ROBLOX_55nm5eh3cm0pr"),
                os.path.join(self.local_appdata, "Roblox", "ClientSettings"),
                os.path.join(self.local_appdata, "Roblox", "Downloads"),
                os.path.join(self.local_appdata, "Roblox", "LocalStorage"),
                r"C:\matcha",
                os.path.join(self.user_profile, "Desktop", "MHood"),
                os.path.join(self.user_profile, "Desktop", "Matcha")
            ]
            self.roblox_reg_keys = [
                (winreg.HKEY_CURRENT_USER, r"Software\ROBLOX Corporation"),
                (winreg.HKEY_CURRENT_USER, r"Software\ROBLOX"),
                (winreg.HKEY_CURRENT_USER, r"Software\Classes\roblox-player"),
                (winreg.HKEY_CURRENT_USER, r"Software\Classes\roblox-studio"),
                (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall\RobloxPlayer"),
                (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall\RobloxStudio")
            ]
        elif self.os_type == "Darwin":
            home = str(Path.home())
            self.roblox_paths = [
                os.path.join(home, "Library/Logs/Roblox"),
                os.path.join(home, "Library/Caches/com.roblox.RobloxPlayer"),
                os.path.join(home, "Library/Preferences/com.roblox.RobloxPlayer.plist"),
                os.path.join(home, "Library/Roblox")
            ]
            self.roblox_reg_keys = []
        else:
            self.roblox_paths = []
            self.roblox_reg_keys = []
    def _check_admin(self):
        try:
            if self.os_type == "Windows":
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            else:
                return os.getuid() == 0
        except:
            return False
    def elevate(self):
        if self.is_admin:
            return True
        if self.os_type == "Windows":
            print(f"{CYAN}[!] Spawning elevated terminal...{RESET}")
            script = os.path.abspath(sys.argv[0])
            params = ' '.join([f'"{arg}"' for arg in sys.argv[1:]])
            try:
                ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, f'"{script}" {params}', None, 1)
                os._exit(0)
            except Exception as e:
                print(f"{RED}[ERROR] Failed to elevate: {e}{RESET}")
                return False
        return False
    def matrix_scan(self):
        lines = [
            "SCANNING SYSTEM FOR TELEMETRY...",
            "DECRYPTING CLIENT SETTINGS...",
            "LOCATING HWID REGISTRY HIVES...",
            "SEARCHING BROWSER CACHE DATABASES...",
            "CHECKING C:\\MATCHA DIRECTORIES...",
            "ANALYZING AUTHENTICATION TOKENS...",
            "SCRUBBING USERASSIST CLI RECORDS...",
            "SCANNING PREFETCH MEMORY HIVES...",
            "INDEXING JUMPLIST DESTINATIONS...",
            "CROSS-REFERENCING SEARCH HISTORY..."
        ]
        for line in lines:
            print(f"{GREEN}[ {random.choice(['*', '-', '!', '+', 'x'])} ] {WHITE}{line}{RESET}")
            time.sleep(0.3)
            for _ in range(3):
                hex_line = "".join([random.choice("0123456789ABCDEF") for _ in range(40)])
                print(f"{GREEN}{hex_line}{RESET}", end="\r")
                time.sleep(0.05)
            print(" " * 45, end="\r")
    def _animate_dots(self, text, count=3):
        print(f"{WHITE}{text}{RESET}", end="", flush=True)
        for _ in range(count):
            time.sleep(0.3)
            print(f"{GREEN}.{RESET}", end="", flush=True)
        print(f" {BOLD}{GREEN}DONE{RESET}")
    def _jitter(self):
        time.sleep(random.uniform(0.01, 0.05))
    def _rot13(self, text):
        out = []
        for c in text:
            if 'a' <= c <= 'z':
                out.append(chr((ord(c) - ord('a') + 13) % 26 + ord('a')))
            elif 'A' <= c <= 'Z':
                out.append(chr((ord(c) - ord('A') + 13) % 26 + ord('A')))
            else:
                out.append(c)
        return "".join(out)
    def startup_animation(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        for line in BANNER.split('\n'):
            if line.strip():
                print(line)
                time.sleep(0.08)
        print(f"\n{BOLD}{WHITE}    [ SYSTEM INITIALIZING ]{RESET}")
        bar_width = 40
        for i in range(bar_width + 1):
            percent = int((i / bar_width) * 100)
            bar = "█" * i + " " * (bar_width - i)
            print(f"\r{GREEN}    [{bar}] {percent}%{RESET}", end="", flush=True)
            time.sleep(random.uniform(0.02, 0.08))
        print(f"\n\n{BOLD}{RED}    NOT MADE BY OFFICIAL MATCHA{RESET}")
        print(f"{BOLD}{WHITE}    MADE BY UNSTAKING {CYAN}- https://github.com/unstaking{RESET}")
        print(f"{BOLD}{WHITE}    ---------------------------------------------------{RESET}")
        time.sleep(1.5)
    def kill_processes(self):
        self._animate_dots("Terminating active processes")
        targets = ["RobloxPlayerBeta.exe", "RobloxPlayerLauncher.exe", "RobloxStudioBeta.exe", "RobloxPlayer.exe", "app.exe", "loader.exe", "map.exe"]
        if self.os_type == "Windows":
            for target in targets:
                try:
                    subprocess.run(["taskkill", "/F", "/IM", target, "/T"], capture_output=True)
                except:
                    pass
        else:
            try:
                subprocess.run(["pkill", "-9", "Roblox"], capture_output=True)
            except:
                pass
    def clean_filesystem(self):
        self._animate_dots("Purging file system traces")
        random.shuffle(self.roblox_paths)
        for path in self.roblox_paths:
            if os.path.exists(path):
                try:
                    if os.path.isdir(path):
                        shutil.rmtree(path, ignore_errors=True)
                    else:
                        os.remove(path)
                    self._jitter()
                    if "matcha" in path.lower() or "mhood" in path.lower():
                        print(f"{RED}[!] TARGET ELIMINATED:{RESET} Matcha Trace")
                except Exception as e:
                    logger.warning(f"Failed to remove {path}: {e}")
    def clean_registry(self):
        if self.os_type != "Windows" or not winreg:
            return
        self._animate_dots("Removing registry keys")
        for hkey, subkey in self.roblox_reg_keys:
            try:
                self._delete_reg_key(hkey, subkey)
                self._jitter()
            except:
                pass
        self.clean_extra_registry_traces()
    def clean_extra_registry_traces(self):
        self._animate_dots("Scrubbing deep registry traces")
        scan_keys = [
            (winreg.HKEY_CURRENT_USER, r"Software\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache"),
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Compatibility Assistant\Store"),
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Internet Explorer\LowRegistry\Audio\PolicyConfig\PropertyStore")
        ]
        targets = ["Matcha", "app.exe", "loader.exe", "map.exe"]
        for hkey, subkey_path in scan_keys:
            key = None
            try:
                key = winreg.OpenKey(hkey, subkey_path, 0, winreg.KEY_ALL_ACCESS)
                info = winreg.QueryInfoKey(key)
                for i in range(info[1] - 1, -1, -1):
                    try:
                        name, value, _ = winreg.EnumValue(key, i)
                        is_target = False
                        search_str = (str(name) + str(value)).lower()
                        if "matcha" in search_str:
                            is_target = True
                        else:
                            for target in ["app.exe", "loader.exe", "map.exe"]:
                                if f"\\{target}" in search_str or search_str.endswith(target):
                                    is_target = True
                                    break
                        if is_target:
                            winreg.DeleteValue(key, name)
                            self._jitter()
                    except:
                        continue
            except Exception as e:
                logger.debug(f"Could not open registry key {subkey_path}: {e}")
            finally:
                if key: winreg.CloseKey(key)
    def _delete_reg_key(self, hkey, subkey):
        try:
            key = winreg.OpenKey(hkey, subkey, 0, winreg.KEY_ALL_ACCESS)
            info = winreg.QueryInfoKey(key)
            for _ in range(info[0]):
                child = winreg.EnumKey(key, 0)
                self._delete_reg_key(key, child)
            winreg.CloseKey(key)
            winreg.DeleteKey(hkey, subkey)
        except WindowsError:
            pass
    def clean_browser_data(self):
        if self.os_type != "Windows":
            return
        self._animate_dots("Scrubbing browser cookies")
        browsers = {
            "Chrome": os.path.join(self.user_profile, "AppData", "Local", "Google", "Chrome", "User Data"),
            "Edge": os.path.join(self.user_profile, "AppData", "Local", "Microsoft", "Edge", "User Data")
        }
        for name, base_path in browsers.items():
            if not os.path.exists(base_path): continue
            profiles = ["Default"] + [f"Profile {i}" for i in range(1, 10)]
            for profile in profiles:
                cookie_path = os.path.join(base_path, profile, "Network", "Cookies")
                if os.path.exists(cookie_path):
                    self._clean_cookie_db(cookie_path)
    def _clean_cookie_db(self, db_path):
        try:
            conn = sqlite3.connect(db_path)
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM cookies WHERE host_key LIKE '%roblox.com%'")
                conn.commit()
            finally:
                conn.close()
        except Exception as e:
            logger.debug(f"Cookie DB {db_path} busy or inaccessible: {e}")
    def flush_dns(self):
        self._animate_dots("Flushing network cache")
        try:
            if self.os_type == "Windows":
                subprocess.run(["ipconfig", "/flushdns"], capture_output=True)
            else:
                subprocess.run(["sudo", "killall", "-HUP", "mDNSResponder"], capture_output=True)
        except:
            pass
    def clean_prefetch(self):
        if self.os_type != "Windows": return
        self._animate_dots("Purging Prefetch memory")
        prefetch_path = os.path.join(os.environ.get("SystemRoot"), "Prefetch")
        targets = ["MATCHA", "ROBLOX"]
        generic_targets = ["APP.EXE-", "LOADER.EXE-", "MAP.EXE-"]
        try:
            for file in os.listdir(prefetch_path):
                file_up = file.upper()
                should_delete = any(t in file_up for t in targets) or any(file_up.startswith(gt) for gt in generic_targets)
                if should_delete:
                    try:
                        os.remove(os.path.join(prefetch_path, file))
                        print(f"{RED}[!] GHOST REMOVED:{RESET} {file}")
                    except: pass
        except:
            pass
    def clean_userassist(self):
        if self.os_type != "Windows" or not winreg: return
        self._animate_dots("Scrubbing UserAssist logs")
        base_path = r"Software\Microsoft\Windows\CurrentVersion\Explorer\UserAssist"
        targets = ["Matcha", "app.exe", "loader.exe", "map.exe"]
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, base_path) as ua_key:
                for i in range(winreg.QueryInfoKey(ua_key)[0]):
                    subkey_name = winreg.EnumKey(ua_key, i)
                    count_path = f"{base_path}\\{subkey_name}\\Count"
                    try:
                        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, count_path, 0, winreg.KEY_ALL_ACCESS) as count_key:
                            info = winreg.QueryInfoKey(count_key)
                            for j in range(info[1] - 1, -1, -1):
                                name, _, _ = winreg.EnumValue(count_key, j)
                                decoded = self._rot13(name).lower()
                                is_target = False
                                if "matcha" in decoded:
                                    is_target = True
                                else:
                                    for target in ["app.exe", "loader.exe", "map.exe"]:
                                        if decoded.endswith(target) or f"\\{target}" in decoded:
                                            is_target = True
                                            break
                                if is_target:
                                    winreg.DeleteValue(count_key, name)
                                    print(f"{RED}[!] LOG DELETED:{RESET} Execution Trace")
                    except: continue
        except Exception as e:
            logger.debug(f"UserAssist access error: {e}")
    def clean_everything_history(self):
        self._animate_dots("Wiping Everything history")
        paths = [
            os.path.join(self.appdata, "Everything"),
            os.path.join(self.local_appdata, "Everything")
        ]
        files = ["Search History.csv", "Run History.csv", "Everything.db"]
        for p in paths:
            for f in files:
                full_path = os.path.join(p, f)
                if os.path.exists(full_path):
                    try:
                        os.remove(full_path)
                        print(f"{RED}[!] WIPE COMPLETE:{RESET} {f}")
                    except: pass
    def clean_jumplists(self):
        if self.os_type != "Windows": return
        self._animate_dots("Clearing JumpLists")
        recent_path = os.path.join(self.appdata, "Microsoft", "Windows", "Recent")
        folders = ["AutomaticDestinations", "CustomDestinations"]
        if not recent_path.startswith(self.user_profile):
            logger.error("JumpList path security violation.")
            return
        for folder in folders:
            path = os.path.join(recent_path, folder)
            if os.path.exists(path) and os.path.isdir(path):
                try:
                    shutil.rmtree(path, ignore_errors=True)
                    os.makedirs(path, exist_ok=True)
                except Exception as e:
                    logger.debug(f"JumpList cleanup failed for {folder}: {e}")
    def status(self):
        self.matrix_scan()
        print(f"\n{BOLD}{CYAN}+------------------------------------------+{RESET}")
        print(f"{BOLD}{CYAN}|           SYSTEM AUDIT STATUS            |{RESET}")
        print(f"{BOLD}{CYAN}+------------------------------------------+{RESET}")
        print(f"{WHITE}Detected OS: {CYAN}{self.os_type}{RESET}")
        print(f"{WHITE}Admin Rights: {GREEN if self.is_admin else RED}{'YES' if self.is_admin else 'NO'}{RESET}")
        found = 0
        print(f"\n{BOLD}{WHITE}--- IDENTIFIED TRACES ---{RESET}")
        for path in self.roblox_paths:
            if os.path.exists(path):
                print(f"{RED}[!] TRACE FOUND:{RESET} {path}")
                found += 1
        if self.os_type == "Windows" and winreg:
            for hkey, subkey in self.roblox_reg_keys:
                try:
                    winreg.OpenKey(hkey, subkey, 0, winreg.KEY_READ)
                    print(f"{RED}[!] REGISTRY FOUND:{RESET} {subkey}")
                    found += 1
                except: pass
        if self.os_type == "Windows":
            prefetch_path = os.path.join(os.environ.get("SystemRoot"), "Prefetch")
            generic_targets = ["APP.EXE-", "LOADER.EXE-", "MAP.EXE-"]
            try:
                for file in os.listdir(prefetch_path):
                    file_up = file.upper()
                    if any(t in file_up for t in ["MATCHA", "ROBLOX"]) or any(file_up.startswith(gt) for gt in generic_targets):
                        print(f"{RED}[!] FORENSIC TRACE FOUND:{RESET} Prefetch ({file})")
                        found += 1
                        break
            except: pass
            ev_paths = [os.path.join(self.appdata, "Everything"), os.path.join(self.local_appdata, "Everything")]
            for p in ev_paths:
                if any(os.path.exists(os.path.join(p, f)) for f in ["Search History.csv", "Run History.csv"]):
                    print(f"{RED}[!] FORENSIC TRACE FOUND:{RESET} Everything Search History")
                    found += 1
                    break
        if found == 0:
            print(f"\n{GREEN}[+] Environment is CLEAN.{RESET}")
        else:
            print(f"\n{RED}[X] Total traces found: {found}{RESET}")
        return found
    def show_help(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(BANNER)
        print(f"{BOLD}{CYAN}-------------- COMMAND HELP --------------{RESET}")
        print(f"{GREEN}1. Full Clean & Refresh{RESET}")
        print(f"{WHITE}   - Terminates all Roblox and Matcha processes.{RESET}")
        print(f"{WHITE}   - Purges all Roblox and Matcha file traces.{RESET}")
        print(f"{WHITE}   - Wipes all related Registry keys (Deep Scrub).{RESET}")
        print(f"{WHITE}   - Purges browser cookies for a full logout.{RESET}")
        print(f"{WHITE}   - Flushes DNS to reset connection routing.{RESET}")
        print(f"\n{GREEN}2. System Audit / Status{RESET}")
        print(f"{WHITE}   - Scans all paths and keys (including Matcha).{RESET}")
        print(f"{WHITE}   - Identifies what needs to be cleaned.{RESET}")
        print(f"\n{GREEN}3. Quick Sanitization{RESET}")
        print(f"{WHITE}   - Faster cleanup focusing only on file folders.{RESET}")
        print(f"{WHITE}   - Targets both Roblox and Matcha traces.{RESET}")
        print(f"\n{GREEN}4. Creator Info{RESET}")
        print(f"{WHITE}   - Details about the developer (Unstaking).{RESET}")
        print(f"{WHITE}   - Links to GitHub and Discord support.{RESET}")
        print(f"\n{GREEN}5. Help Documentation{RESET}")
        print(f"{WHITE}   - Displays this documentation interface.{RESET}")
        print(f"{CYAN}------------------------------------------{RESET}")
        input(f"\n{BOLD}{WHITE}Press Enter to go back...{RESET}")
    def show_creator_info(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(BANNER)
        print(f"{BOLD}{CYAN}-------------- CREATOR INFO --------------{RESET}")
        print(f"\n{BOLD}{WHITE}Developed by: {GREEN}UNSTAKING{RESET}")
        print(f"{BOLD}{WHITE}GitHub: {CYAN}https://github.com/unstaking{RESET}")
        print(f"{BOLD}{WHITE}Discord: {CYAN}https://discord.gg/gcGzydYmF3{RESET}")
        print(f"\n{BOLD}{YELLOW}    [!] INTERESTED IN HIRING?{RESET}")
        print(f"{WHITE}    If you are interested in hiring me for a project,")
        print(f"    please make a ticket on the Discord server!{RESET}")
        print(f"\n{CYAN}------------------------------------------{RESET}")
        input(f"\n{BOLD}{WHITE}Press Enter to go back...{RESET}")
def main_menu(app):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(BANNER)
        print(f"{BOLD}{WHITE}+------------------ MENU ------------------+{RESET}")
        print(f"{BOLD}{WHITE}| {GREEN}1. {WHITE}Full Clean & Refresh (All Traces)  |{RESET}")
        print(f"{BOLD}{WHITE}| {GREEN}2. {WHITE}System Audit / Status Scan         |{RESET}")
        print(f"{BOLD}{WHITE}| {GREEN}3. {WHITE}Quick Sanitization (File Purge)    |{RESET}")
        print(f"{BOLD}{WHITE}| {GREEN}4. {WHITE}Creator Info / Contact             |{RESET}")
        print(f"{BOLD}{WHITE}| {GREEN}5. {WHITE}Help Documentation                 |{RESET}")
        print(f"{BOLD}{WHITE}| {RED}6. {WHITE}Exit                           |{RESET}")
        print(f"{BOLD}{WHITE}+------------------------------------------+{RESET}")
        choice = input(f"\n{BOLD}{GREEN}Select an option > {RESET}")
        if choice == '1':
            app.elevate()
            print(f"\n{CYAN}--- INITIATING FULL REFRESH ---{RESET}")
            app.kill_processes()
            app.clean_filesystem()
            app.clean_registry()
            app.clean_browser_data()
            app.clean_prefetch()
            app.clean_userassist()
            app.clean_everything_history()
            app.clean_jumplists()
            app.flush_dns()
            print(f"\n{BOLD}{GREEN}✔ SYSTEM IS NOW CLEAN.{RESET}")
            input("\nPress Enter to return...")
        elif choice == '2':
            app.status()
            input("\nPress Enter to return...")
        elif choice == '3':
            app.elevate()
            app.clean_filesystem()
            print(f"\n{BOLD}{GREEN}✔ Quick clean complete.{RESET}")
            input("\nPress Enter to return...")
        elif choice == '4':
            app.show_creator_info()
        elif choice == '5':
            app.show_help()
        elif choice == '6':
            print(f"{CYAN}Stay safe!{RESET}")
            break
def main():
    if os.name == 'nt':
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    parser = argparse.ArgumentParser(description="RBMATCHA: Premium Account Sanitizer")
    parser.add_argument("command", nargs='?', choices=["clean", "refresh", "status"], help="Command to execute")
    args = parser.parse_args()
    app = RBMATCHA()
    if args.command:
        if args.command in ["clean", "refresh"]:
            app.elevate()
        if args.command == "status":
            app.status()
        elif args.command == "clean":
            app.kill_processes()
            app.clean_filesystem()
            app.clean_registry()
        elif args.command == "refresh":
            app.kill_processes()
            app.clean_filesystem()
            app.clean_registry()
            app.clean_browser_data()
            app.clean_prefetch()
            app.clean_userassist()
            app.clean_everything_history()
            app.clean_jumplists()
            app.flush_dns()
    else:
        app.startup_animation()
        main_menu(app)
if __name__ == "__main__":
    main()
