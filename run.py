"""
Quick Start Script for 3D QR Code Generator
Run this file to launch the application.
"""

import subprocess
import sys
import os

def main():
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the main application
    main_script = os.path.join(script_dir, "src", "main.py")
    
    # Run the main application
    subprocess.run([sys.executable, main_script])

if __name__ == "__main__":
    main()
