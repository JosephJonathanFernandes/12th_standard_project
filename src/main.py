"""
main.py - Entry point for Hospital Management System
"""
import sys
from src.menu import main_menu

def run():
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)

if __name__ == "__main__":
    run()
