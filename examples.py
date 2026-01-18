#!/usr/bin/env python3
"""
Example usage script for Juragan Sawit
Demonstrates various features and use cases
"""

import os
import sys

# Example commands to try
examples = {
    "1. Basic scan": "python JuraganSawit.py -u github",
    "2. Quick mode (popular platforms)": "python JuraganSawit.py -u username --mode quick",
    "3. Deep mode (all platforms)": "python JuraganSawit.py -u username --mode deep",
    "4. Accurate mode (high reliability)": "python JuraganSawit.py -u username --mode accurate",
    "5. With HTML report": "python JuraganSawit.py -u username --html report.html",
    "6. With JSON export": "python JuraganSawit.py -u username --json data.json",
    "7. With CSV export": "python JuraganSawit.py -u username --csv results.csv",
    "8. Fuzzy search": "python JuraganSawit.py -u username --fuzzy --fuzzy-level high",
    "9. Specific platforms": "python JuraganSawit.py -u username --platform github,twitter,instagram",
    "10. By category": "python JuraganSawit.py -u username --category developer",
    "11. Verbose output": "python JuraganSawit.py -u username -v",
    "12. All reports": "python JuraganSawit.py -u username --html report.html --json data.json --csv results.csv",
}

def main():
    print("=" * 70)
    print("🌴 JURAGAN SAWIT - Example Usage")
    print("=" * 70)
    print("\nAvailable examples:\n")
    
    for name, command in examples.items():
        print(f"{name}")
        print(f"   $ {command}\n")
    
    print("=" * 70)
    print("\nTo run an example:")
    print("1. Copy the command above")
    print("2. Replace 'username' with actual username")
    print("3. Run in terminal")
    print("\nFor help: python JuraganSawit.py --help")
    print("=" * 70)

if __name__ == '__main__':
    main()
