# RBMATCHA

RBMATCHA is a technical utility for sanitizing Windows environments of Roblox-related artifacts and third-party execution traces. It performs deep removal of file system data, registry keys, and forensic logs that persist after standard uninstallation.

### Disclaimer
This software is provided for educational and research purposes only. The author is not responsible for any system damage or data loss resulting from its use. RBMATCHA is not affiliated with the official Matcha software; it is designed to remove traces of it.

## Technical Features

- **Process Control:** Terminates all active Roblox and third-party loader processes using taskkill and system signals.
- **Path Cleanup:** Deep-scans and deletes specific directories including C:\matcha, desktop traces (MHood/Matcha), and standard Local/Roaming AppData.
- **Registry Modification:** Deletes recursive keys from HKEY_CURRENT_USER targeting MuiCache, UserAssist records, and Compatibility Assistant stores.
- **Forensic Scrubbing:** 
    - **Prefetch:** Wipes executive memory files to prevent boot-time detection.
    - **UserAssist:** Decodes and clears ROT13 execution logs.
    - **VoidTools Integration:** Detects and clears Everything search/run history databases.
    - **JumpLists:** Clears AutomaticDestinations and CustomDestinations records.
- **Browser Data:** Directly modifies SQLite databases to purge roblox.com cookies from Chrome and Edge profiles.
- **Network:** Hardware-level DNS cache flushing.

## Installation and Requirements

### System Requirements
- Windows 10 or 11.
- Python 3.8+ installed and added to PATH.
- Administrative privileges (required for Prefetch and Registry access).

### Setup
1. Clone the repository.
2. Ensure you have the necessary permissions to run Python scripts.
3. Use `RBMATCHA.bat` to launch the automated interface or run via terminal.

## Usage

### Interactive Mode
Launch the main script to access the selection menu:
```
python rbmatcha.py
```

### CLI Arguments
- `clean`: Terminates processes and purges directories.
- `refresh`: Full sanitization including browser data and network cache.
- `status`: Audits the system for existing traces without modifying files.

---
**Developer: Unstaking**
**Repository: https://github.com/unstaking/rbmatcha**
