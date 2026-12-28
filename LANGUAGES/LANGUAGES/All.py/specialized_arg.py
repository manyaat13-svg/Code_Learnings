# hands on
def show_patient_status(patientID:str,appointment_status:str)->str:
    print("Patient",patientID,":",appointment_status)


show_patient_status("PT201","confirmed")
show_patient_status("PT609","completed")


# default parameter
def create_account(name,account_type="standard"):
    print("Name:",name,"Account type:",account_type)


create_account("Manya")
create_account("Manya","premium")


# *args
def add_all(*args):
    total = 0
    print("Values received:", args)
    for num in args:
        total += num
    print(total)

add_all(1,2,3)


# hands ON (*args)
def calc_total_marks(*args):
    total = 0
    print("Marks:",args)
    for num in args:
        total += num
    print("total marks:",total)

calc_total_marks(18,19,20,10)


# hands ON (**kwargs)
def show_person(**kwargs):
    print(kwargs)


show_person(name="manya", age=18, city="Pune")



def show_book_details(**kwargs):
    print(kwargs)

show_book_details(title="Python basics",author="Anita rao", edition="3rd")



# packing and unpacking

def display_flight(flight_number, destination, departure_time):
    """displays flight details"""#docstring
    print("Flight:", flight_number)
    print("Destination:", destination)
    print("Departure:", departure_time)


def show_customer(customer_name, membership_status):
    print("Customer:", customer_name)
    print("Membership:", membership_status)


# Store flight details in a tuple
flight_details = ("AI302", "Mumbai", "9:15 AM")

# Unpack the tuple using *
display_flight(*flight_details)

print()  # Adds a blank line

# Store customer details in a dictionary
customer_details = {
    "customer_name": "Neha",
    "membership_status": "Platinum"
}

# Unpack the dictionary using **
show_customer(**customer_details)


