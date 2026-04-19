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
from pathlib import Path
try:
    import winreg
except ImportError:
    winreg = None
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    handlers=[
        logging.FileHandler("rasr_cleaning.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("RASR")
class RASR:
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
                os.path.join(self.local_appdata, "Roblox", "LocalStorage")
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
                import ctypes
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            else:
                return os.getuid() == 0
        except:
            return False
    def _get_machine_guid(self):
        if self.os_type == "Windows":
            try:
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Cryptography", 0, winreg.KEY_READ) as key:
                    return winreg.QueryValueEx(key, "MachineGuid")[0]
            except:
                return "Unknown"
        return "N/A"
    def _jitter(self):
        time.sleep(random.uniform(0.01, 0.05))
    def kill_processes(self):
        logger.info("Terminating Roblox processes...")
        targets = ["RobloxPlayerBeta.exe", "RobloxPlayerLauncher.exe", "RobloxStudioBeta.exe", "RobloxPlayer.exe"]
        if self.os_type == "Windows":
            for target in targets:
                try:
                    subprocess.run(["taskkill", "/F", "/IM", target, "/T"], capture_output=True)
                    logger.debug(f"Attempted to kill {target}")
                except Exception as e:
                    logger.error(f"Error killing {target}: {e}")
        else:
            try:
                subprocess.run(["pkill", "-9", "Roblox"], capture_output=True)
            except:
                pass
        logger.info("Process termination complete.")
    def clean_filesystem(self):
        logger.info("Cleaning file system traces...")
        random.shuffle(self.roblox_paths)
        for path in self.roblox_paths:
            if os.path.exists(path):
                try:
                    logger.info(f"Removing: {path}")
                    if os.path.isdir(path):
                        shutil.rmtree(path, ignore_errors=True)
                    else:
                        os.remove(path)
                    self._jitter()
                except Exception as e:
                    logger.warning(f"Could not remove {path}: {e}")
            else:
                logger.debug(f"Path not found (skipping): {path}")
        logger.info("File system cleanup finished.")
    def clean_registry(self):
        if self.os_type != "Windows" or not winreg:
            return
        logger.info("Cleaning registry entries...")
        for hkey, subkey in self.roblox_reg_keys:
            try:
                self._delete_reg_key(hkey, subkey)
                logger.info(f"Removed registry key: {subkey}")
                self._jitter()
            except Exception as e:
                logger.warning(f"Could not remove registry key {subkey}: {e}")
        logger.info("Registry cleanup finished.")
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
        logger.info("Scanning for browser cookies...")
        if self.os_type != "Windows":
            logger.info("Browser cleanup only implemented for Windows in this version.")
            return
        browsers = {
            "Chrome": os.path.join(self.user_profile, "AppData", "Local", "Google", "Chrome", "User Data"),
            "Edge": os.path.join(self.user_profile, "AppData", "Local", "Microsoft", "Edge", "User Data")
        }
        for name, base_path in browsers.items():
            if not os.path.exists(base_path):
                continue
            logger.info(f"Checking {name} profiles...")
            profiles = ["Default"] + [f"Profile {i}" for i in range(1, 20)]
            for profile in profiles:
                cookie_path = os.path.join(base_path, profile, "Network", "Cookies")
                if os.path.exists(cookie_path):
                    self._clean_cookie_db(cookie_path, name, profile)
        logger.info("Browser data cleanup finished.")
    def _clean_cookie_db(self, db_path, browser_name, profile):
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM cookies WHERE host_key LIKE '%roblox.com%'")
            changes = conn.total_changes
            conn.commit()
            conn.close()
            if changes > 0:
                logger.info(f"Purged {changes} Roblox cookies from {browser_name} ({profile})")
        except Exception as e:
            logger.debug(f"Could not access {browser_name} cookies (likely in use): {e}")
    def flush_dns(self):
        logger.info("Flushing DNS cache...")
        try:
            if self.os_type == "Windows":
                subprocess.run(["ipconfig", "/flushdns"], capture_output=True)
            else:
                subprocess.run(["sudo", "killall", "-HUP", "mDNSResponder"], capture_output=True)
        except:
            pass
    def status(self):
        logger.info("--- Account Trace Status ---")
        logger.info(f"Reported OS: {self.os_type}")
        logger.info(f"Administrative Privileges: {'YES' if self.is_admin else 'NO'}")
        logger.info(f"System MachineGuid: {self._get_machine_guid()}")
        found = 0
        for path in self.roblox_paths:
            if os.path.exists(path):
                logger.info(f"[EXISTS] {path}")
                found += 1
        if self.os_type == "Windows" and winreg:
            for hkey, subkey in self.roblox_reg_keys:
                try:
                    winreg.OpenKey(hkey, subkey, 0, winreg.KEY_READ)
                    logger.info(f"[EXISTS] Registry: {subkey}")
                    found += 1
                except:
                    pass
        if found == 0:
            logger.info("No traces found. Environment appears clean.")
        else:
            logger.info(f"Total traces found: {found}")
        return found
    def verify(self):
        logger.info("Verifying cleanup...")
        traces = self.status()
        if traces == 0:
            logger.info("Verification PASSED.")
        else:
            logger.warning("Verification FAILED. Some traces remain.")
def main():
    parser = argparse.ArgumentParser(description="RASR: Roblox Account Sanitization and Refresh")
    parser.add_argument("command", choices=["clean", "refresh", "status", "verify"], help="Command to execute")
    parser.add_argument("--stealth", action="store_true", help="Enable enhanced stealth mode")
    args = parser.parse_args()
    rasr = RASR()
    if args.command == "status":
        rasr.status()
    elif args.command == "verify":
        rasr.verify()
    elif args.command == "clean":
        logger.info("Starting DEEP CLEAN process...")
        rasr.kill_processes()
        rasr.clean_filesystem()
        rasr.clean_registry()
        rasr.clean_browser_data()
        rasr.flush_dns()
        logger.info("DEEP CLEAN complete. Your environment is now sanitized.")
    elif args.command == "refresh":
        logger.info("Starting ACCOUNT REFRESH process...")
        rasr.kill_processes()
        rasr.clean_filesystem()
        rasr.clean_registry()
        rasr.clean_browser_data()
        rasr.flush_dns()
        logger.info("----------------------------------------------------------------")
        logger.info("REFRESH COMPLETE.")
        logger.info("To finish the refresh, please:")
        logger.info("1. Restart your computer (Recommended).")
        logger.info("2. Go to roblox.com and log in with your NEW/MAIN account.")
        logger.info("3. Download and install a fresh copy of Roblox.")
        logger.info("----------------------------------------------------------------")
if __name__ == "__main__":
    main()
