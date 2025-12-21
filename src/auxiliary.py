"""
auxiliary.py - Auxiliary emergency code logic
"""
def handle_auxiliary_code():
    print("Auxiliary Emergency Code")
    age = input("Enter age:")
    name = input("Enter names:")
    gender = input("Enter gender:")
    city = input("Enter city:")
    apt = input("Enter apt:")
    print(f"File contains ['age', 'Name', 'gender', 'city', 'apt']")
    print([age, name, gender, city, apt])
    d = input("enter d:")
    if d == "1":
        print("go to room 14 and meet the emergency doctor immediately")
    elif d == "0":
        print("go to room 12 and see resident doctor")
    elif d == "2":
        print("go to room 18 and fill details on those devices with help of the nurses there")
    else:
        print("Invalid emergency code.")
