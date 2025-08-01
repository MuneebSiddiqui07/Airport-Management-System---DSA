import sys
import datetime
import pytz
import csv
from tkinter import messagebox
import re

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
        Gates_List = ['A7', 'A2', 'A1', 'A6', 'A3', 'A10', 'A9', 'A8', 'A5', 'A4',"A11","A12","A14","A15"]
        for flight, priority in list_treap:
            if priority >= -15  and priority <= 5:
                Gate_Flights.append(flight)

    elif option == 2: # For Departure
        Gates_List = ['D7', 'D2', 'D1', 'D6', 'D3', 'D10', 'D9', 'D8', 'D5', 'D4',"D15","D11","D14","D12","D13"]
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

def Assign_Runway(list_treap, option):
    Runway_Treap = None
    runway_allocation = []

    Runway_Flights = []
    for flight, priority in list_treap:
        if priority >= 0 and priority <= 5:
            Runway_Flights.append(flight)

    if option == 1:
        Runway_List = ['5', '3', '2', '6', '1', '4']
    elif option == 2:
        Runway_List = ['7', '9', '8', '11', '12', '10']

    print("Runway_Flights:", Runway_Flights)
    print("Runway_List:", Runway_List)

    if len(Runway_List) >= len(Runway_Flights):
        for Runway_num in Runway_List[:len(Runway_Flights)]:
            Runway_Treap = insert_node(Runway_Treap, Runway_num, 1)
        for Runway_num in Runway_List[len(Runway_Flights):]:
            Runway_Treap = insert_node(Runway_Treap, Runway_num, 0)

        runway_treap_list_original = reverse_inorder_traversal_priority(Runway_Treap)
        runway_treap_list = [runway for runway, priority in runway_treap_list_original if priority == 1]

        print("runway_treap_list:", runway_treap_list)

        index = 0
        for flight in Runway_Flights:
            if index < len(runway_treap_list):
                runway_allocation.append((flight, runway_treap_list[index]))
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
            runway_allocation.append((flight, runway_treap_list[index]))    
            
            if index + 1 <= len(Runway_List)-1:
                index += 1
            else:
                break

        count = 0
        Runway_Flights = Runway_Flights[index+1:]
        for remaining_flight in Runway_Flights:
            runway_allocation.append((remaining_flight, "No Runway Available - Conduct a Go Around!"))    
            count += 1

    print("runway_allocation:", runway_allocation)
    return runway_allocation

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

def get_status(arrival_time):
    current_time = current_time_in_karachi()

    arrival = datetime.datetime.strptime(arrival_time, "%H:%M")
    current_time = datetime.datetime.strptime(current_time.strftime("%H:%M"), "%H:%M")

    if arrival < current_time:
        return "Landed"
    else:
        return "On Time"
    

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

def get_departure_status(departure_time):
    current_time = current_time_in_karachi()

    departure = datetime.datetime.strptime(departure_time, "%H:%M")
    current_time = datetime.datetime.strptime(current_time.strftime("%H:%M"), "%H:%M")

    if departure < current_time:
        return "Departed"
    else:
        return "On Time"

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



def add_flight(treap,filename):
    flag = None
    # treap = None
    flight_info = read_flight_info(filename)
    # treap = insert_flight_details(treap, flight_info)
    flight_number = input("Enter Flight Number: ")
    airline = input("Enter Airline: ")
    gate_number = input("Enter Gate Number: ")
    departure_city = input("Enter Departure City: ")
    arrival_city = input("Enter Arrival City: ")
    departure_time = input("Enter Departure Time (HH:MM): ")
    arrival_time = input("Enter Arrival Time (HH:MM): ")

    # Add flight to Treap
    arrival_time_str = arrival_time
    arrival_time = datetime.datetime.strptime(arrival_time_str, "%H:%M")
    current_time = current_time_in_karachi()
    arrival_time = pytz.timezone('Asia/Karachi').localize(arrival_time.replace(year=current_time.year, month=current_time.month, day=current_time.day))
    priority = int((arrival_time - current_time).total_seconds()//60)
    if priority >= -15 and priority <= 45:  # Within 15 minutes before and 45 minutes after current time
        treap = insert_node(treap, flight_number, priority)
        flag = True
    else:
        flag = False

        

    # Write flight details to CSV file
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([flight_number, airline, gate_number, departure_city, arrival_city, departure_time, arrival_time_str])
        flag = True
    
    if flag==True:
        print("Successfully added")
    return treap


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
        messagebox.showinfo("Flight Removed", f"Flight number {flight_number} removed successfully.")
    else:
        print("Flight number not found.")
        messagebox.showwarning("Flight Not Found", f"Flight number {flight_number} not found.")


from pathlib import Path


from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage


OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / Path(r"/Users/macenergy/Documents/Habib University /CS /Projectfinal/build/assets/frame0")


def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


from tkinter import Tk, Button, Frame, Label

# Define the function to execute when the "Arrivals" button is clicked
'''ARRIVALS------------------------'''
def A_main(frame):
    filename = "dataproject.csv"
    flight_info = read_flight_info(filename)

    # Initialize the Treap
    treap = None

    # Insert flight details into the Treap
    treap = A_insert_flight_details(treap, flight_info)

    # Reverse inorder traversal to get the flights in order of priority
    list_treap = reverse_inorder_traversal_priority(treap)

    # Get gate allocation for arrival flights
    gates_list = Assign_Gate(list_treap, 1)

    # Define column headings and their corresponding colors
    column_headings = ["Flight", "Airline", "Arrival Time", "Gate Number", "Departure City", "Status"]
    column_colors = ["green", "blue", "brown", "orange", "purple", "#FF6347"]

    # Display column headings with colors
    for idx, (heading, color) in enumerate(zip(column_headings, column_colors)):
        heading_label = Label(frame, text=heading, font=("Arial", 20, "bold"), fg="white", bg=color)
        heading_label.grid(row=0, column=idx, padx=5, pady=5, sticky="nsew")

    # Display flight schedule in the provided frame
    for idx, (flight_number, _) in enumerate(list_treap):
        flight_details = flight_info.get(flight_number)
        if flight_details:
            # Get arrival status
            arrival_time = flight_details[6]
            arrival_status = get_status(arrival_time)

            # Find the gate number assigned to the current flight
            gate_number = next((gate for flight, gate in gates_list if flight == flight_number), "Not Assigned")

            # Define flight detail colors
            flight_colors = ["black", "black", "black", "black", "black", "black"]

            # Create a Label widget for each flight detail with corresponding color
            flight_details_labels = [
                Label(frame, text=flight_number, font=("Arial", 18, "bold"), fg="green", bg=flight_colors[0]),
                Label(frame, text=flight_details[1], font=("Arial", 18, "bold"), fg="cyan", bg=flight_colors[1]),
                Label(frame, text=arrival_time, font=("Arial", 18, "bold"), fg="brown", bg=flight_colors[2]),
                Label(frame, text=gate_number, font=("Arial", 18, "bold"), fg="orange", bg=flight_colors[3]),
                Label(frame, text=flight_details[3], font=("Arial", 18, "bold"), fg="purple", bg=flight_colors[4]),
                Label(frame, text=arrival_status, font=("Arial", 18, "bold"), fg="red", bg=flight_colors[5])
            ]

            # Display flight details labels
            for i, (label, color) in enumerate(zip(flight_details_labels, flight_colors)):
                label.grid(row=idx + 1, column=i, padx=5, pady=5, sticky="nsew")

    # Set column weights to align columns in the center
    for idx in range(len(column_headings)):
        frame.grid_columnconfigure(idx, weight=1)

    return list_treap

def on_arrivals_button_click():
    # Create a new window
    arrivals_window = Tk()
    arrivals_window.geometry("1800x1200")
    arrivals_window.title("Arrivals Flight Schedule")
    
    # Create a frame to display arrival flights
    arrivals_frame = Frame(arrivals_window)
    arrivals_frame.pack(fill="both", expand=True)

    # Call the A_main() function to display arrival flights within the frame
    list_treap = A_main(arrivals_frame)

    # Create a frame to display runway allocation
    runway_frame = Frame(arrivals_window)
    runway_frame.pack(fill="both", expand=True)

    # Call the Runway_display() function to display runway allocation within the frame
    Runway_display(runway_frame, list_treap)

# Define the Runway_display() function to display runway allocation

def Runway_display(frame, list_treap):
    # Display runway allocation for arrival flights
    runway_allocation = Assign_Runway(list_treap, 1)
    print(runway_allocation)
    if runway_allocation:
        # Create a Label for the runway allocation
        runway_label = Label(frame, text="Runway Allocation", font=("Arial", 20, "bold"), fg="yellow")
        runway_label.pack()

        # Display runway allocation information
        for flight, runway in runway_allocation:
            if runway == "No Runway Available - Conduct a Go Around!":
                runway_info_label = Label(frame, text=f"{flight} : {runway}", font=("Arial", 18, "bold"), fg= "red")
                runway_info_label.pack()

            else:
                runway_info_label = Label(frame, text=f"{flight} will take Runway Number: {runway}", font=("Arial", 18, "bold"), fg="orange")
                runway_info_label.pack()

'''DEPARTURES------------------------'''
def on_departures_button_click():
    # Create a new window for departures
    departures_window = Tk()
    departures_window.geometry("1800x1200")
    departures_window.title("Departures Flight Schedule")
    
    # Create a frame to display departure flights
    departures_frame = Frame(departures_window)
    departures_frame.pack(fill="both", expand=True)
    
    # Call the B_main() function to display departure flights within the frame
    list_treap = B_main(departures_frame)

    # Call the Departure_Runway_display() function to display runway allocation
    runway_frame = Frame(departures_window)
    runway_frame.pack(fill="both", expand=True)

    # Call the Departure_Runway_display() function to display runway allocation within the frame
    Departure_Runway_display(runway_frame, list_treap)

# Define the B_main() function to display departure flights
def Departure_Runway_display(frame, list_treap):
    # Display runway allocation for departure flights
    runway_allocation = Assign_Runway(list_treap, 2)
    if runway_allocation:
        # Create a Label for the runway allocation
        runway_label = Label(frame, text="Departure Runway Allocation", font=("Arial", 20, "bold"), fg="yellow")
        runway_label.pack()

        # Display runway allocation information
        for flight, runway in runway_allocation:
            if runway == "No Runway Available - Conduct a Go Around!":
                runway_info_label = Label(frame, text=f"{flight} : {runway}", font=("Arial", 18, "bold"), fg= "red")
                runway_info_label.pack()

            else:
                runway_info_label = Label(frame, text=f"{flight} will take Runway Number: {runway}", font=("Arial", 18, "bold"), fg="green")
                runway_info_label.pack()

def B_main(frame):
    filename = "dataproject.csv"
    flight_info = read_flight_info(filename)

    # Initialize the Treap
    treap = None

    # Insert flight details into the Treap
    treap = D_insert_flight_details(treap, flight_info)

    # Reverse inorder traversal to get the flights in order of priority
    list_treap = reverse_inorder_traversal_priority(treap)

    # Get gate allocation for departure flights
    gates_list = Assign_Gate(list_treap, 2)

    # Define column headings and their corresponding colors
    column_headings = ["Flight", "Airline", "Gate Number", "Departure Time", "Status"]
    column_colors = ["green", "blue", "orange", "brown", "#FF6347"]

    # Display column headings with colors
    for idx, (heading, color) in enumerate(zip(column_headings, column_colors)):
        heading_label = Label(frame, text=heading, font=("Arial", 20, "bold"), fg="white", bg=color)
        heading_label.grid(row=0, column=idx, padx=5, pady=5, sticky="nsew")

    # Display flight schedule in the provided frame
    for idx, (flight_number, _) in enumerate(list_treap):
        flight_details = flight_info.get(flight_number)
        if flight_details:
            # Get departure status
            departure_time = flight_details[5]
            departure_status = get_departure_status(departure_time)

            # Find the gate number assigned to the current flight
            gate_number = next((gate for flight, gate in gates_list if flight == flight_number), "Not Assigned")

            # Define flight detail colors
            flight_colors = ["black", "black", "black", "black", "black"]

            # Create a Label widget for each flight detail with corresponding color
            flight_details_labels = [
                Label(frame, text=flight_number, font=("Arial", 18, "bold"), fg="green", bg=flight_colors[0]),
                Label(frame, text=flight_details[1], font=("Arial", 18, "bold"), fg="cyan", bg=flight_colors[1]),
                Label(frame, text=gate_number, font=("Arial", 18, "bold"), fg="orange", bg=flight_colors[2]),
                Label(frame, text=departure_time, font=("Arial", 18, "bold"), fg="yellow", bg=flight_colors[3]),
                Label(frame, text=departure_status, font=("Arial", 18, "bold"), fg="red", bg=flight_colors[4])
            ]

            # Display flight details labels
            for i, (label, color) in enumerate(zip(flight_details_labels, flight_colors)):
                label.grid(row=idx + 1, column=i, padx=5, pady=5, sticky="nsew")

    # Set column weights to align columns in the center
    for idx in range(len(column_headings)):
        frame.grid_columnconfigure(idx, weight=1)

    return list_treap


'''LOGIN--------------------'''
def on_login_button_click():
    # Call the login process
    userinfo = login_reader("logininfo.csv")
    login(userinfo)

# Define the function to read login information from a CSV file
def login_reader(filename):
    userinfo = {}

# Your existing GUI code
window = Tk()
window.geometry("1200x1000")
window.configure(bg="#000000")
window.title("KARACHI AIRPORT DISPLAY AND MANAGEMENT SYSTEM")
heading_canvas = Canvas(window, bg="#192A56", highlightthickness=0)
heading_canvas.pack(fill="x", padx=20, pady=20)

    # Add the heading text
heading_canvas.create_text(500, 50, text="WELCOME TO KARACHI AIRPORT MANAGEMENT SYSTEM", font=("InknutAntiqua Black", 34,"bold"), fill="#FDF5E6")

'''BUTTONS-------------------------------------'''
# Create the "Arrivals" button
button_1 = Button(
    text="ARRIVALS",
    bg="#00BFFF",
    fg="#000000",
    font=("InknutAntiqua Black", 30, "bold"),
    borderwidth=0,
    highlightthickness=0,
    relief="flat",
    command=on_arrivals_button_click  # Call on_arrivals_button_click() when the button is clicked
)
button_1.place(x=130.0, y=300.0, width=323.0, height=149.0)




button_image_2 = PhotoImage(file=relative_to_assets("button_2.png"))
button_2 = Button(
    text="DEPARTURES",
    bg="#FFFFFF",
    fg="#000000",
    font=("InknutAntiqua Black", 30, "bold"),
    borderwidth=0,
    highlightthickness=0,
    relief="flat",
    command=on_departures_button_click  # Call on_departures_button_click() when the button is clicked
)
button_2.place(x=722.0, y=300.0, width=320.0, height=149.0)


def validate_login(login_window, employee_number_entry, password_entry, access_code_entry):
    # Get the values entered by the user
    employee_number = employee_number_entry.get()
    password = password_entry.get()
    access_code = access_code_entry.get()

    # Call the login function to validate credentials
    userinfo = login_reader("logininfo.csv")
    if userinfo is not None:
        login_successful = login(userinfo, employee_number, password, access_code)

        # Close the login window if login is successful
        if login_successful:
            messagebox.showinfo("Login Successful", "Access Granted: You are now logged in!")
            login_window.destroy()
            # Open a new window for flight management
            open_flight_management_window()
        else:
            messagebox.showerror("Login Failed", "Access Denied: Incorrect employee number, password, or access code.")
    else:
        messagebox.showerror("Error", "Failed to read user info from file.")

def on_login_button_click():
    # Create a new window for login
    login_window = Tk()
    login_window.geometry("400x300")
    login_window.title("Login")

    # Create labels and entry widgets for employee number, password, and access code
    Label(login_window, text="Employee Number:").pack()
    employee_number_entry = Entry(login_window)
    employee_number_entry.pack()

    Label(login_window, text="Password:").pack()
    password_entry = Entry(login_window, show="*")
    password_entry.pack()

    Label(login_window, text="Access Code:").pack()
    access_code_entry = Entry(login_window, show="*")
    access_code_entry.pack()

    # Function to validate login credentials
    def validate_login_wrapper():
        validate_login(login_window, employee_number_entry, password_entry, access_code_entry)

    # Create a login button to trigger the login process
    login_button = Button(login_window, text="Proceed", command=validate_login_wrapper)
    login_button.pack()

    # Run the login window
    login_window.mainloop()
'''ADD FLIGHT--------'''
def on_add_flight_button_click():
    # Function to handle the addition of a flight
    def open_add_flight_window():
        # Create a new window for adding a flight
        add_flight_window = Tk()
        add_flight_window.geometry("400x500")  # Increased height to accommodate the button
        add_flight_window.title("Add Flight")

        # Input fields for flight details
        flight_number_label = Label(add_flight_window, text="Flight Number:")
        flight_number_label.pack()
        flight_number_entry = Entry(add_flight_window)
        flight_number_entry.pack()

        airline_label = Label(add_flight_window, text="Airline:")
        airline_label.pack()
        airline_entry = Entry(add_flight_window)
        airline_entry.pack()

        # Gate number set to 0 by default
        gate_number_entry = "0"

        departure_city_label = Label(add_flight_window, text="Departure City:")
        departure_city_label.pack()
        departure_city_entry = Entry(add_flight_window)
        departure_city_entry.pack()

        arrival_city_label = Label(add_flight_window, text="Arrival City:")
        arrival_city_label.pack()
        arrival_city_entry = Entry(add_flight_window)
        arrival_city_entry.pack()

        departure_time_label = Label(add_flight_window, text="Departure Time (HH:MM):")
        departure_time_label.pack()
        departure_time_entry = Entry(add_flight_window)
        departure_time_entry.pack()

        arrival_time_label = Label(add_flight_window, text="Arrival Time (HH:MM):")
        arrival_time_label.pack()
        arrival_time_entry = Entry(add_flight_window)
        arrival_time_entry.pack()

        # Function to add flight details
        def add_flight_details():
            filename = "dataproject.csv"
            while True:
                # Get flight details from the input fields
                flight_number = flight_number_entry.get().strip().upper()
                airline = airline_entry.get().strip()
                departure_city = departure_city_entry.get().strip().capitalize()
                arrival_city = arrival_city_entry.get().strip().capitalize()
                departure_time = departure_time_entry.get().strip()
                arrival_time = arrival_time_entry.get().strip()

                # Error checking for flight number
                if not re.match(r"^[A-Z]{2}\d{3}$", flight_number):
                    messagebox.showerror("Invalid Flight Number", "Invalid flight number. Please enter two capital letters followed by three digits.")
                    return
                with open(filename, 'r') as file:
                    csv_reader = csv.reader(file)
                    for row in csv_reader:
                        if row[0] == flight_number:
                            messagebox.showerror("Flight Already Exists", f"Flight number {flight_number} is already present in the schedule. Could not add flight.")
                            return 

                # Error checking for airline
                if not all(char.isalpha() or char.isspace() for char in airline):
                    messagebox.showerror("Invalid Airline", "Invalid airline. Please enter only letters and spaces.")
                    return

                # Error checking for departure city
                if not departure_city.isalpha() or not departure_city[0].isupper():
                    messagebox.showerror("Invalid Departure City", "Invalid departure city. Please enter a string of letters with the first letter capital.")
                    return

                # Error checking for arrival city
                if not arrival_city.isalpha() or not arrival_city[0].isupper():
                    messagebox.showerror("Invalid Arrival City", "Invalid arrival city. Please enter a string of letters with the first letter capital.")
                    return

                # Error checking for departure time
                if not re.match(r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$", departure_time):
                    messagebox.showerror("Invalid Departure Time", "Invalid departure time. Please enter a time in 24-hour format (HH:MM).")
                    return

                # Error checking for arrival time
                if not re.match(r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$", arrival_time):
                    messagebox.showerror("Invalid Arrival Time", "Invalid arrival time. Please enter a time in 24-hour format (HH:MM).")
                    return

                # If all input is valid, break the loop
                break

            # Write flight details to CSV file
            with open("dataproject.csv", 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([flight_number, airline, gate_number_entry, departure_city, arrival_city, departure_time, arrival_time])

            # Close the add flight window
            add_flight_window.destroy()

            # Display success message
            messagebox.showinfo("Flight Added", "Flight successfully added!")

        # Add button to confirm flight addition
        add_flight_button = Button(add_flight_window, text="Add this flight", command=add_flight_details)
        add_flight_button.pack()

        # Run the add flight window
        add_flight_window.mainloop()

    # Call the function to open the add flight window
    open_add_flight_window()





'''REMOVE FLIGHT-------'''

def on_remove_flight_button_click():
    # Function to remove a flight
    def remove_flight(filename, flight_number):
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
            return True
        else:
            return False

    # Function to handle the removal of a flight
    def remove_flight_window():
        # Create a new window for removing a flight
        remove_flight_window = Tk()
        remove_flight_window.geometry("400x200")
        remove_flight_window.title("Remove Flight")

        # Input field for flight number
        flight_number_label = Label(remove_flight_window, text="Enter Flight Number:")
        flight_number_label.pack()
        flight_number_entry = Entry(remove_flight_window)
        flight_number_entry.pack()

        # Function to remove flight
        def remove_flight_details():
            flight_number = flight_number_entry.get()
            if remove_flight("dataproject.csv", flight_number):  # Call the remove_flight function with the flight number
                messagebox.showinfo("Flight Removed", f"Flight number {flight_number} removed successfully.")
            else:
                messagebox.showwarning("Flight Not Found", f"Flight number {flight_number} not found.")
            remove_flight_window.destroy()  # Close the window after removing flight

        # Button to remove flight
        remove_flight_button = Button(remove_flight_window, text="Remove This Flight", command=remove_flight_details)
        remove_flight_button.pack()

        # Run the remove flight window
        remove_flight_window.mainloop()

    # Call the function to open the remove flight window
    remove_flight_window()


def open_flight_management_window():
    # Create a new window for flight management
    flight_management_window = Tk()
    flight_management_window.geometry("1000x800")
    flight_management_window.title("Flight Management")

    # Add flight button
    add_flight_button = Button(
        flight_management_window,
        text="Add Flight",
        bg="#2C3E50",  # Darkish blue background color
        fg="#C0392B",  # Dark reddish font color
        font=("InknutAntiqua Black", 26, "bold"),
        borderwidth=0,
        highlightthickness=0,
        relief="flat",
        command=on_add_flight_button_click  # Replace on_add_flight_button_click with your function
    )
    add_flight_button.place(x=100, y=100, width=400, height=200)  # Adjust position and size as needed

    # Remove flight button
    remove_flight_button = Button(
        flight_management_window,
        text="Remove Flight",
        bg="#2C3E50",  # Darkish blue background color
        fg="#C0392B",  # Dark reddish font color
        font=("InknutAntiqua Black", 26, "bold"),
        borderwidth=0,
        highlightthickness=0,
        relief="flat",
        command=on_remove_flight_button_click  # Replace on_remove_flight_button_click with your function
    )
    remove_flight_button.place(x=100, y=400, width=400, height=200)  # Adjust position and size as needed

    # Run the flight management window
    flight_management_window.mainloop()
# Define the login function to validate credentials
def login(userinfo, employee_number, password, access_code):
    # Validate the user credentials
    if employee_number in userinfo.keys():
        employee_email, employee_password, employee_access_code = userinfo[employee_number]
        if employee_password == password and employee_access_code == access_code:
            print("ACCESS GRANTED: You are now logged in!")
            return True
        else:
            print("ACCESS DENIED: Incorrect password or access code!")
    else:
        print("ACCESS DENIED: Employee number not found!")
    return False

def login_reader(filename):
    userinfo = {}

    try:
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
    except Exception as e:
        print("Error reading login info:", e)
        return None

    return userinfo

# Call on_login_button_click() when the button is clicked
button_3 = Button(
    text="LOGIN",
    bg="#2C3E50",  # Darkish blue background color
    fg="#C0392B",  # Dark reddish font color
    font=("InknutAntiqua Black", 26, "bold"),
    borderwidth=0,
    highlightthickness=0,
    relief="flat",
    command=on_login_button_click
)
button_3.place(x=453.0, y=600.0, width=255.0, height=62.0)


'''SINGUP======================================================'''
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


def signup(main_window, filename):
    signup_window = Tk()
    signup_window.title("Sign Up")
    signup_window.geometry("500x450")

    def validate_employee_number():
        emp_number = emp_number_entry.get()
        if not emp_number.isdigit() or len(emp_number) > 5:
            messagebox.showerror("Invalid Employee Number", "Invalid employee number. Please enter a number with at most 5 digits.")
        elif check_existing_employee_number(emp_number, filename):
            messagebox.showerror("Account Already Exists", "An account already exists with this employee number.")
        else:
            validate_employee_name()

    def validate_employee_name():
        emp_name = emp_name_entry.get()
        if any(char.isdigit() or char.isspace() for char in emp_name):
            messagebox.showerror("Invalid Employee Name", "Invalid employee name. Name should not contain numbers or spaces.")
        else:
            validate_email()

    def validate_email():
        emp_email = emp_email_entry.get()
        if "@" not in emp_email:
            messagebox.showerror("Invalid Email", "Invalid email. Please enter a valid email address.")
        elif check_existing_email(emp_email, filename):
            messagebox.showerror("Account Already Exists", "An account already exists with this email.")
        else:
            validate_password()

    def validate_password():
        emp_password = emp_password_entry.get()
        if not re.match(r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$", emp_password):
            messagebox.showerror("Invalid Password", "Invalid password. Password must be at least 8 characters long and contain at least one letter, one number, and one special character.")
        else:
            validate_key()

    def validate_key():
        key = key_entry.get()
        if key != "0000":
            messagebox.showerror("Signup Not Granted", "Invalid key. Signup not granted.")
        else:
            generate_access_code()

    def generate_access_code():
        emp_number = emp_number_entry.get()
        emp_name = emp_name_entry.get()
        emp_email = emp_email_entry.get()
        emp_password = emp_password_entry.get()

        access_code = emp_name[:2] + emp_number + "A"

        with open(filename, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([emp_number, emp_name, emp_email, emp_password, access_code.upper()])

        # Display the access code in a message box
        messagebox.showinfo("Signup Successful", f"Signed up successfully. Your access code is: {access_code.upper()}")

        signup_window.destroy()

    emp_number_label = Label(signup_window, text="Employee Number:")
    emp_number_label.grid(row=0, column=0)
    emp_number_entry = Entry(signup_window)
    emp_number_entry.grid(row=0, column=1)

    emp_name_label = Label(signup_window, text="Employee Name:")
    emp_name_label.grid(row=1, column=0)
    emp_name_entry = Entry(signup_window)
    emp_name_entry.grid(row=1, column=1)

    emp_email_label = Label(signup_window, text="Email:")
    emp_email_label.grid(row=2, column=0)
    emp_email_entry = Entry(signup_window)
    emp_email_entry.grid(row=2, column=1)

    emp_password_label = Label(signup_window, text="Password:")
    emp_password_label.grid(row=3, column=0)
    emp_password_entry = Entry(signup_window, show="*")
    emp_password_entry.grid(row=3, column=1)

    key_label = Label(signup_window, text="Key:")
    key_label.grid(row=4, column=0, padx=10, pady=5)
    key_entry = Entry(signup_window, show="*")
    key_entry.grid(row=4, column=1, padx=10, pady=5)

    signup_button = Button(signup_window, text="Sign Up Now", command=validate_employee_number)
    signup_button.grid(row=5, column=1)

    signup_window.mainloop()

button_image_4 = PhotoImage(file=relative_to_assets("button_4.png"))
button_4 = Button(
    text="SIGNUP",
    bg="#2C3E50",  # Darkish blue background color
    fg="#C0392B",  # Dark reddish font color
    font=("InknutAntiqua Black", 26, "bold"),
    borderwidth=0,
    highlightthickness=0,
    relief="flat",
    command=lambda: signup(window, "logininfo.csv")
)
button_4.place(x=453.0, y=700.0, width=255.0, height=62.0)


window.resizable(False, False)
window.mainloop()
