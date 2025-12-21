"""
worker.py - Worker management logic
"""
def register_worker():
    name = input("Enter Worker Name:")
    age = input("Enter Age:")
    work_type = input("Enter type of work:")
    phone = input("Enter Phone number:")
    # TODO: Insert into database
    print("SUCCESSFULLY REGISTERED")

def show_worker_details(all_records=False):
    if all_records:
        # TODO: Fetch all worker records from database
        print("Showing all worker details...")
    else:
        name = input("Enter the name:")
        # TODO: Fetch worker details by name
        print(f"Details for worker: {name}")
