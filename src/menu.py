"""
menu.py - Main menu and authentication logic
"""
import sys
from src.patient import register_patient, show_patient_details
from src.doctor import register_doctor, show_doctor_details
from src.worker import register_worker, show_worker_details
from src.auxiliary import handle_auxiliary_code

def authenticate():
    username = input("Enter user name:")
    password = input("Enter the password:")
    # Replace with secure authentication in production
    if username == "jonathan" and password == "jonathan":
        print("WELCOME TO HOSPITAL")
        return True
    else:
        print("wrong username & password")
        return False

def main_menu():
    if not authenticate():
        sys.exit(1)
    while True:
        print("""
        ---------------------------------------------
        HOSPITAL MANAGEMENT SYSTEM
        ---------------------------------------------
        GOD WISHES YOU
        1.LOGIN
        2.EXIT
        """)
        choice = input("ENTER YOUR CHOICE:")
        if choice == "1":
            sub_menu()
        elif choice == "2":
            sys.exit(0)
        else:
            print("Invalid choice.")

def sub_menu():
    while True:
        print("""
        1.Registering Patient details
        2.Registering Doctor details
        3.Registering Worker details
        4.Total patient details
        5.Total doctor details
        6.Total worker details
        7.Patient detail
        8.Doctor detail
        9.Worker detail
        10.Exit
        """)
        choice = input("ENTER YOUR CHOICE:")
        if choice == "1":
            register_patient()
        elif choice == "2":
            register_doctor()
        elif choice == "3":
            register_worker()
        elif choice == "4":
            show_patient_details(all_records=True)
        elif choice == "5":
            show_doctor_details(all_records=True)
        elif choice == "6":
            show_worker_details(all_records=True)
        elif choice == "7":
            show_patient_details()
        elif choice == "8":
            show_doctor_details()
        elif choice == "9":
            show_worker_details()
        elif choice == "10":
            sys.exit(0)
        else:
            print("Invalid choice.")
