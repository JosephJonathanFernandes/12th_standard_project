"""
patient.py - Patient management logic
"""
def register_patient():
    name = input("Enter Patient Name:")
    age = input("Enter Age:")
    problem = input("Enter the Problem/Disease:")
    phone = input("Enter Phone number:")
    # TODO: Insert into database
    print("SUCCESSFULLY REGISTERED")

def show_patient_details(all_records=False):
    if all_records:
        # TODO: Fetch all patient records from database
        print("Showing all patient details...")
    else:
        name = input("Enter the name:")
        # TODO: Fetch patient details by name
        print(f"Details for patient: {name}")
