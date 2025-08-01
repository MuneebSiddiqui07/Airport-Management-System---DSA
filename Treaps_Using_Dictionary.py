import sys
import datetime
import pytz
import csv

# -----------------------------------------Treap Funcitons----------------------------------------- #

# Function to insert a node into the Treap
def insert_node(treap, key, priority):
    # If the Treap is empty, create a new node with the key, priority, and no children
    if treap == None:
        return {'key': key, 'priority': priority, 'left': None, 'right': None}
        
    # If the key is less than the current node's key, insert into the left subtree
    if key < treap['key']:
        treap['left'] = insert_node(treap['left'], key, priority)
        # Check if the left child's priority is less than the current node's priority, if so, perform a right rotation
        if treap['left']['priority'] < treap['priority']:
            treap = rotate_right(treap)
    else:
        # If the key is greater than or equal to the current node's key, insert into the right subtree
        treap['right'] = insert_node(treap['right'], key, priority)
        # Check if the right child's priority is less than the current node's priority, if so, perform a left rotation
        if treap['right']['priority'] < treap['priority']:
            treap = rotate_left(treap)
    
    return treap

# Function to perform a right rotation
def rotate_right(treap):
    # Store the new root of the subtree
    new_root = treap['left']
    # Update pointers for the rotation
    treap['left'] = new_root['right']
    new_root['right'] = treap
    # Return the new root
    return new_root

# Function to perform a left rotation
def rotate_left(treap):
    # Store the new root of the subtree
    new_root = treap['right']
    # Update pointers for the rotation
    treap['right'] = new_root['left']
    new_root['left'] = treap
    # Return the new root
    return new_root

def reverse_inorder_traversal_priority(treap):

    if treap is None:
        return []

    # Traverse left subtree
    left_list = reverse_inorder_traversal_priority(treap['left'])
    # Traverse right subtree
    right_list = reverse_inorder_traversal_priority(treap['right'])

    # Collect current node's key and priority
    current_node = (treap['key'], treap['priority'])

    # Combine left subtree list, current node, and right subtree list
    result = left_list + [current_node] + right_list

    # Sort the result list based on priority
    result.sort(key=get_priority)

    return result


# -----------------------------------------Helper Functions----------------------------------------- #

# Function to calculate the current time in Karachi
def current_time_in_karachi():
    local_now = datetime.datetime.now()
    karachi_tz = pytz.timezone('Asia/Karachi')
    karachi_now = local_now.astimezone(karachi_tz)
    return karachi_now

def current_time_in_karachi_str():
    local_now = datetime.datetime.now()
    karachi_tz = pytz.timezone('Asia/Karachi')
    karachi_now = local_now.astimezone(karachi_tz)
    karachi_time_str = karachi_now.strftime('%H:%M')
    return karachi_time_str


# Function to get the priority from a tuple
def get_priority(tuple):
    return tuple[1]


# Function to read flight information from CSV file
def read_flight_info(filename):
    flight_info = {}
    with open(filename, "r") as myfile:
        file = csv.reader(myfile)
        heading = next(file)

        for line in file:
            flight_info[line[0]] = line

    return flight_info



# -----------------------------------------Gate Allocation----------------------------------------- #

def Assign_Gate(list_treap, option):
    # 0 means gate not assigned
    # 1 means gate assgned 

    Gate_Treap = None
    Result_List = [] # Will be a tuple (flight_number, gate_number)

    Gate_Flights = []
    if option == 1: # For Arrival
        Gates_List = ['A7', 'A2', 'A1', 'A6', 'A3', 'A10', 'A9', 'A8', 'A5', 'A4']
        for flight, priority in list_treap:
            if priority >= -15  and priority <= 5:
                Gate_Flights.append(flight)

    elif option == 2: # For Departure
        Gates_List = ['D7', 'D2', 'D1', 'D6', 'D3', 'D10', 'D9', 'D8', 'D5', 'D4']
        for flight, priority in list_treap:
            if priority >= 0  and priority <= 120:
                Gate_Flights.append(flight)


    if len(Gates_List) >= len(Gate_Flights):
        for Gate_num in Gates_List[:len(Gate_Flights)]:
            Gate_Treap = insert_node(Gate_Treap, Gate_num, 1)
        for Gate_num in Gates_List[len(Gate_Flights):]:
            Gate_Treap = insert_node(Gate_Treap, Gate_num, 0)
    
    else:
        for Gate_num in Gates_List:
            Gate_Treap = insert_node(Gate_Treap, Gate_num, 1)
            
    gate_treap_list_original = reverse_inorder_traversal_priority(Gate_Treap)
    # print(gate_treap_list_original)

    gate_treap_list = []
    for gate, priority in gate_treap_list_original:
        if priority == 1:
            gate_treap_list.append(gate)
    # print(gate_treap_list)

    index = 0
    for flight in Gate_Flights:
        Result_List.append((flight, gate_treap_list[index]))
        index += 1 

    return Result_List

# -----------------------------------------Runway Allocation----------------------------------------- #

def Assign_Runway(list_treap,option):
    Runway_Treap = None

    Runway_Flights = []
    for flight, priority in list_treap:
        if priority >= 0  and priority <= 5:
            Runway_Flights.append(flight)

    if option == 1:
        Runway_List = ['5','3','2','6','1','4']
    elif option == 2:
        Runway_List = ['7','9','8','11','12','10']
        
    if len(Runway_List) >= len(Runway_Flights):
        for Runway_num in Runway_List[:len(Runway_Flights)]:
            Runway_Treap = insert_node(Runway_Treap, Runway_num, 1)
        for Runway_num in Runway_List[len(Runway_Flights):]:
            Runway_Treap = insert_node(Runway_Treap, Runway_num, 0)
    
        runway_treap_list_original = reverse_inorder_traversal_priority(Runway_Treap)
        # print(runway_treap_list_original)
        
        runway_treap_list = []
        for runway, priority in runway_treap_list_original:
            if priority == 1:
                runway_treap_list.append(runway)
        # print(runway_treap_list)
    
        index = 0
        for flight in Runway_Flights:
            print(flight, "will take Runway Number: ", str(runway_treap_list[index]))    
            index += 1

    else:
        for Runway_num in Runway_List:
            Runway_Treap = insert_node(Runway_Treap, Runway_num, 1)
        
        runway_treap_list_original = reverse_inorder_traversal_priority(Runway_Treap)
        # print(runway_treap_list_original)

        runway_treap_list = []
        for runway, priority in runway_treap_list_original:
            runway_treap_list.append(runway)
        # print(runway_treap_list)

        index = 0
        for flight in Runway_Flights:
            print(flight, "will take Runway Number: ", str(runway_treap_list[index]))    
            
            if index + 1 <= len(Runway_List)-1:
                index += 1
            else:
                break

        count = 0
        Runway_Flights = Runway_Flights[index+1:]
        for remaining_flight in Runway_Flights:
            print("No Runway Currently Available.", remaining_flight, "Is Waiting For A Free Runway.")    
            count += 1
    


# ----------------------------------------------Arrival---------------------------------------------- #


# Function to insert flight details into the Treap
def A_insert_flight_details(treap, flight_info):
    current_time = current_time_in_karachi()

    for flight_number, details in flight_info.items():
        arrival_city = details[4]  # Arrival city from flight info
        if arrival_city != 'Karachi':
            continue  # Skip flights not arriving in Karachi

        arrival_time_str = details[6]  # Arrival time string from flight info
        arrival_time = datetime.datetime.strptime(arrival_time_str, "%H:%M")
        
        # Convert arrival time to offset-aware datetime
        arrival_time = pytz.timezone('Asia/Karachi').localize(arrival_time.replace(year=current_time.year, month=current_time.month, day=current_time.day))
        
        # Calculate priority based on arrival time compared to current time
        priority = int((arrival_time - current_time).total_seconds()//60)
        if priority >= -15 and priority <= 60:  # Within 15 minutes before and 60 minutes after current time
            # Insert flight into Treap
            # print("Priority: ", priority)
            # print("arrival Time: ", arrival_time)
            # print("current time: ", current_time)
            treap = insert_node(treap, flight_number, priority)

    return treap


# Function to display flight schedule board
def A_display_flight_schedule(list_treap, flight_info):
    current_time = current_time_in_karachi()

    print("Arrivals Flight Schedule Board For Karachi Airport")
    print("========================================")
    print("Current Time in Karachi:", current_time.strftime("%Y-%m-%d %H:%M"))
    print("Flights within 15 minutes before and 2 hours after current time:")
    print("=====================================================================")


    for flight_number , priority in list_treap:
        if flight_number in flight_info:
            flight_details = flight_info[flight_number]
            arrival_time = flight_details[6]
            print("Arrival Time:", arrival_time)
            print("Airline:", flight_details[1])
            print("Flight Number:", flight_number)
            Gates_List = Assign_Gate(list_treap, 1)
            found = False
            for Flight, Gate in Gates_List:
                if flight_number == Flight:
                    found = True
                    break
            if found == True:
                print("Gate Number:", Gate)
            else:
                print("Gate Number:", "Not Assigned")
            print("Departure City:", flight_details[3])
            print("Departure Time:", flight_details[5])
            # Determine flight status based on arrival time compared to current time
            arrival = datetime.datetime.strptime(arrival_time, "%H:%M")
            current_time = datetime.datetime.strptime(current_time_in_karachi_str(), "%H:%M")
            if arrival < current_time:
                print("Status: Landed")
            else:
                print("Status: On Time")
            print()  # Add empty line for better readability


# ----------------------------------------------Departure---------------------------------------------- #


# Function to insert flight details into the Treap
def D_insert_flight_details(treap, flight_info):
    current_time = current_time_in_karachi()

    for flight_number, details in flight_info.items():
        departure_city = details[3]  # Departure city from flight info
        if departure_city != 'Karachi':
            continue  # Skip flights not departing from Karachi

        departure_time_str = details[5]  # Departure time string from flight info
        departure_time = datetime.datetime.strptime(departure_time_str, "%H:%M")
        
        # Convert Departure time to offset-aware datetime
        departure_time = pytz.timezone('Asia/Karachi').localize(departure_time.replace(year=current_time.year, month=current_time.month, day=current_time.day))
        
        # Calculate priority based on arrival time compared to current time
        priority = int((departure_time - current_time).total_seconds()//60)
        if priority >= -15 and priority <= 180:  # Within 15 minutes before and 3 hours after current time
            # Insert flight into Treap
            # print("Priority: ", priority)
            # print("arrival Time: ", arrival_time)
            # print("current time: ", current_time)
            treap = insert_node(treap, flight_number, priority)

    return treap


# Function to display flight schedule board
def D_display_flight_schedule(list_treap, flight_info):
    current_time = current_time_in_karachi()

    print("Departure Flight Schedule Board For Karachi Airport")
    print("========================================")
    print("Current Time in Karachi:", current_time.strftime("%Y-%m-%d %H:%M"))
    print("Flights within 15 minutes before and 3 hours after current time:")
    print("=====================================================================")


    for flight_number , priority in list_treap:
        if flight_number in flight_info:
            flight_details = flight_info[flight_number]
            departure_time = flight_details[5]
            print("Departure Time:", departure_time)
            print("Airline:", flight_details[1])
            print("Flight Number:", flight_number)
            Gates_List = Assign_Gate(list_treap, 1)
            found = False
            for Flight, Gate in Gates_List:
                if flight_number == Flight:
                    found = True
                    break
            if found == True:
                print("Gate Number:", Gate)
            else:
                print("Gate Number:", "Not Assigned")
            print("Departure City:", flight_details[3])
            print("Departure Time:", flight_details[5])
            # Determine flight status based on arrival time compared to current time
            departure = datetime.datetime.strptime(departure_time, "%H:%M")
            current_time = datetime.datetime.strptime(current_time_in_karachi_str(), "%H:%M")
            if departure < current_time:
                print("Status: Departed")
            else:
                print("Status: On Time")
            print()  # Add empty line for better readability


def A_main():

    filename = "dataproject.csv"
    flight_info = read_flight_info(filename)

    # Initialize the Treap
    treap = None

    # Insert flight details into the Treap
    treap = A_insert_flight_details(treap, flight_info)

    # print("\nInorder Traversal of the Treap based on Priority:")
    list_treap = reverse_inorder_traversal_priority(treap)
    # print(list_treap)

    # Display flight schedule board
    A_display_flight_schedule(list_treap, flight_info)
    print("=====================================================================")
    print()
    print()

    print("Alloted Runways for Arrival Flights:")
    Assign_Runway(list_treap,1)

    print()
    print()

    return treap

def B_main():

    filename = "dataproject.csv"
    flight_info = read_flight_info(filename)

    # Initialize the Treap
    treap = None

    # Insert flight details into the Treap
    treap = D_insert_flight_details(treap, flight_info)

    # print("\nInorder Traversal of the Treap based on Priority:")
    list_treap = reverse_inorder_traversal_priority(treap)
    # print(list_treap)

    # Display flight schedule board
    D_display_flight_schedule(list_treap, flight_info)
    print("=====================================================================")
    print()
    print()

    print("Alloted Runways for Departure Flights:")
    Assign_Runway(list_treap,2)


    return treap

A_main()
B_main()



# -----------------------------------------Admin Functions----------------------------------------- #

# Main function


def add_flight(treap, filename):
    while True:
        # Initialize flight details
        flight_number = ""
        airline = ""
        gate_number = '0'
        departure_city = ""
        arrival_city = ""
        departure_time = ""
        arrival_time = ""

        # Validate and input flight number
        while True:
            flight_number = input("Enter Flight Number (Two capital letters followed by 3 digits): ")
            if re.match(r'^[A-Z]{2}\d{3}$', flight_number):
                break
            else:
                print("Invalid flight number format. Please enter two capital letters followed by 3 digits.")
        
        with open(filename, 'r') as file:
                    csv_reader = csv.reader(file)
                    for row in csv_reader:
                        if row[0] == flight_number:
                            print("Flight Already Exists", f"Flight number {flight_number} is already present in the schedule. Could not add flight.")
                            return 

        # Validate and input airline
        while True:
            airline = input("Enter Airline (Letters and spaces only): ")
            if re.match(r'^[A-Za-z\s]+$', airline):
                break
            else:
                print("Invalid airline format. Please enter letters and spaces only.")

        # Validate and input departure city
        while True:
            departure_city = input("Enter Departure City (First letter capital, letters only): ")
            if re.match(r'^[A-Z][a-z]+$', departure_city):
                break
            else:
                print("Invalid departure city format. Please enter a city with the first letter capitalized.")

        # Validate and input arrival city
        while True:
            arrival_city = input("Enter Arrival City (First letter capital, letters only): ")
            if re.match(r'^[A-Z][a-z]+$', arrival_city):
                break
            else:
                print("Invalid arrival city format. Please enter a city with the first letter capitalized.")

        # Validate and input departure time
        while True:
            departure_time = input("Enter Departure Time (HH:MM, 24-hour format): ")
            if is_valid_time_format(departure_time):
                break
            else:
                print("Invalid time format. Please enter time in HH:MM format in 24-hour format.")

        # Validate and input arrival time
        while True:
            arrival_time = input("Enter Arrival Time (HH:MM, 24-hour format): ")
            if is_valid_time_format(arrival_time):
                break
            else:
                print("Invalid time format. Please enter time in HH:MM format in 24-hour format.")
        
        # Add flight to Treap if within range
        arrival_time_str = arrival_time
        arrival_time = datetime.datetime.strptime(arrival_time_str, "%H:%M")
        current_time = current_time_in_karachi()
        arrival_time = pytz.timezone('Asia/Karachi').localize(arrival_time.replace(year=current_time.year, month=current_time.month, day=current_time.day))
        priority = int((arrival_time - current_time).total_seconds() // 60)
        if priority >= -15 and priority <= 45:  # Within 15 minutes before and 45 minutes after current time
            treap = insert_node(treap, flight_number, priority)
            
        
        # Write flight details to CSV file
        with open(filename, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([flight_number, airline, gate_number, departure_city, arrival_city, departure_time, arrival_time_str])
            print("Successfully added ")
            print('')
        
        another_flight = input("Do you want to add another flight? (yes/no): ")
        if another_flight.lower() != 'yes':
            break

    return treap

def is_valid_time_format(time_str):
    try:
        datetime.datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False

def remove_flight(filename):
    flight_number = input("Enter flight number to remove flight:  ")
    # Read the contents of the CSV file into memory
    flight_data = []
    found = False
    with open(filename, 'r') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            if row[0] != flight_number:  # Check if flight number matches
                flight_data.append(row)
            else:
                found = True

    # If flight number was found, rewrite the updated data back to the CSV file
    if found:
        with open(filename, 'w', newline='') as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(flight_data)
        print("Flight number", flight_number, "removed successfully.")
    else:
        print("Flight number not found.")


def login_reader(filename):
    userinfo = {}

    print("WELCOME TO KARACHI AIRPORT MANAGEMENT SYSTEM - FLIGHT DEPARTMENT")
    print()
    print("Please login to continue")

    with open(filename, "r") as file:
        csv_reader = csv.reader(file)
        headers = next(csv_reader)  # Skip headers
        for row in csv_reader:
            employee_number = row[0]
            employee_email = row[2]
            employee_password = row[3]
            employee_access_code = row[4]
            employee_info = (employee_email, employee_password, employee_access_code)
            userinfo[employee_number] = employee_info
    return userinfo


def login(userinfo):
    found = False
    while True:
        employee_number = input("Enter your Employee Number: ")
        if employee_number in userinfo.keys():
            password = input("Enter your Password: ")
            employee_email, employee_password, employee_access_code =  userinfo[employee_number]
            if employee_password == password:
                print("ENTER ACCESS CODE")
                access_code = input("Enter access code: ")
                if access_code == employee_access_code:
                    print("ACCESS GRANTED: YOU ARE NOW OPERATING IN KARACHI AIRPORT MANAGEMENT SYSTEM - FLIGHT DEPT")
                    print("=====================================================================")
                    print()
                    print()
                    
                    found = True
                    return found
                else:
                    print("INVALID ACCESS CODE")
                    print("=====================================================================")
                    print()
                    print()
                    return found
            else:
                print("ACCESS NOT GRANTED - INCORRECT PASSWORD")
                print("=====================================================================")
                print()
                print()
                return found

            
        
        else:
            print("You do not have access to this terminal")
            print("=====================================================================")
            print()
            print()
            return found
        
import csv
import re

def check_existing_employee_number(emp_number, filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == emp_number:
                return True
    return False

def check_existing_email(emp_email, filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[2] == emp_email:
                return True
    return False

def signup(filename):
    key = 0000
    print('')
    print("WELCOME - PLEASE ENTER YOUR CREDENTIALS TO SIGN UP")
    print('')
    print("YOU WILL BE NEEDING SOMEONE AUTHORIZED TO ENTER THE KEY")
    print('')
    
    # Validate employee number
    while True:
        emp_number = input("PLEASE ENTER YOUR EMPLOYEE NUMBER: ")
        if not emp_number.isdigit() or len(emp_number) > 5:
            print("Invalid employee number. Please enter a number with at most 5 digits.")
        elif check_existing_employee_number(emp_number, filename):
            print("ACCOUNT ALREADY EXISTS")
        else:
            break

    # Validate employee name
    while True:
        emp_name = input("PLEASE ENTER YOUR EMPLOYEE NAME: ")
        if any(char.isdigit() or char.isspace() for char in emp_name):
            print("Invalid employee name. Name should not contain numbers or spaces.")
        else:
            break

    # Validate email
    while True:
        emp_email = input("PLEASE ENTER YOUR EMAIL: ")
        if "@" not in emp_email:
            print("Invalid email. Please enter a valid email address.")
        elif check_existing_email(emp_email, filename):
            print("ACCOUNT ALREADY EXISTS")
        else:
            break

    # Validate password
    while True:
        emp_password = input("PLEASE ENTER YOUR PASSWORD: ")
        if not re.match(r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$", emp_password):
            print("Invalid password. Password must be at least 8 characters long and contain at least one letter, one number, and one special character.")
        else:
            break

    # Generate access code
    while True:
        key_input = input("PLEASE ENTER A VALID KEY - YOU WILL NEED THE HEAD TO DO THIS:  ")
        if key_input != "0000":
            print("INVALID KEY ! ")
        else:
            access_code = emp_name[:2] + emp_number + "A"

            # Write data to CSV file
            with open(filename, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([emp_number, emp_name, emp_email, emp_password, access_code.upper()])

            print("SIGNED UP SUCCESSFULLY")
            break

 

def start():
    flag = None
    treap = A_main()
    userinfo = login_reader("logininfo.csv")



    print("-----------------------------------")
    print("TO LOGIN SELECT : 1")
    print('')
    print("TO SIGNUP SELECT : 2")
    print('')
    option1 = input("ENTER OPTION HERE :   ")
    while option1 not in ["1", "2"]:
        print("INVALID OPTION SELECTED")
        option1 = input("ENTER OPTION HERE :   ")
        
    if option1 == "1":
        flag = login(userinfo)
        if flag == True:
            print('')
            print("TO  ADD   FLIGHT ENTER : 1")
            print('')
            print("TO REMOVE FLIGHT ENTER : 2")
            print("=========================================")
            option = input("ENTER OPTION SELECTED HERE:   ")
            while option not in ["1", "2"]:
                print("INVALID OPTION SELECTED")
                option = input("ENTER OPTION SELECTED HERE:   ")
                
            if option == "1":
                add_flight(treap, "dataproject.csv")
            elif option == "2":
                remove_flight("dataproject.csv")
                
    elif option1 == "2":
        signup("logininfo.csv")
    
    
    return treap
            

start()
    