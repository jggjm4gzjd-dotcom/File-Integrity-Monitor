# File-Integrity-Monitor
Python based File Integrity Monitoring tool uses SHA-256 hashing to establish a baseline and detect unauthorized changes in files
# File Integrity Monitor

A Python-based file integrity monitoring tool that uses SHA-256 hashing to detect changes made to a file.

## Features

- Generates SHA-256 hashes for files
- Creates a trusted baseline for integrity checking
- Detects when a monitored file has been modified
- Stores baseline information using JSON
- Displays the original and current hashes when a change is detected
- Handles missing files, directories, and permission errors
- Provides clear integrity status messages

## How It Works

The program calculates a SHA-256 hash of the selected file and stores it as a baseline.

When the file is checked again, the program generates a new hash and compares it with the stored baseline.

If the hashes match, the file is verified as unchanged. If the hashes are different, the program warns the user that the file has been modified.

## Example Output

### Baseline Created

FILE INTEGRITY MONITOR

SHA-256 Hash:
[hash value]

✅ No existing baseline found.
✅ New baseline created.
Integrity Status: BASELINE ESTABLISHED

### File Verified

✅ File is unchanged.
Integrity Status: VERIFIED

### Change Detected

⚠️ WARNING: File has been modified.
Integrity Status: CHANGE DETECTED

## Technologies Used

- Python 3
- hashlib
- JSON
- os

## Security Concepts Demonstrated

This project demonstrates several concepts used in cybersecurity and system monitoring:

- File integrity monitoring
- Cryptographic hashing
- SHA-256
- Baseline comparison
- Change detection
- Error handling

## Purpose

This project was created as a hands-on cybersecurity exercise to explore how cryptographic hashes can be used to verify file integrity and identify unexpected file modifications.
