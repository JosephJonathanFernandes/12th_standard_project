"""
doctor.py - Doctor management logic
"""
def register_doctor():
    name = input("Enter Doctor Name:")
    age = input("Enter Age:")
    department = input("Enter the Department:")
    phone = input("Enter Phone number:")
    # TODO: Insert into database
    print("SUCCESSFULLY REGISTERED")

def show_doctor_details(all_records=False):
    if all_records:
        # TODO: Fetch all doctor records from database
        print("Showing all doctor details...")
    else:
        name = input("Enter the name:")
        # TODO: Fetch doctor details by name
        print(f"Details for doctor: {name}")
