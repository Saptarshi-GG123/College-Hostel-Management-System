STUDENT_FILE = "students.txt"
ROOM_FILE = "rooms.txt"
COMPLAINT_FILE = "complaints.txt"
FEE_FILE = "fees.txt"


def create_files():
    try:
        file = open(STUDENT_FILE, "r")
        file.close()
    except FileNotFoundError:
        file = open(STUDENT_FILE, "a")
        file.close()

    try:
        file = open(ROOM_FILE, "r")
        file.close()
    except FileNotFoundError:
        file = open(ROOM_FILE, "a")
        file.write("101,2,2\n")
        file.write("102,2,1\n")
        file.write("103,2,1\n")
        file.close()

    try:
        file = open(COMPLAINT_FILE, "r")
        file.close()
    except FileNotFoundError:
        file = open(COMPLAINT_FILE, "a")
        file.close()

    try:
        file = open(FEE_FILE, "r")
        file.close()
    except FileNotFoundError:
        file = open(FEE_FILE, "a")
        file.close()


def student_management():
    while True:
        print("\n--- STUDENT MANAGEMENT ---")
        print("1. Register Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Enter Student ID: ")
            name = input("Enter Student Name: ")

            file = open(STUDENT_FILE, "r")
            lines = file.readlines()
            file.close()

            for line in lines:
                data = line.split(",")
                if data[0] == student_id:
                    print("Student already registered.")
                    break
            else:
                file = open(STUDENT_FILE, "a")
                file.write(student_id + "," + name + ",Not Allocated\n")
                file.close()

                print("Student registered successfully.")
                fee_file = open(FEE_FILE, "a")
                fee_file.write(student_id + ",Pending\n")
                fee_file.close()

                print("Student registered successfully.")

        elif choice == "2":
            print("\n--- STUDENT LIST ---")

            file = open(STUDENT_FILE, "r")
            lines = file.readlines()
            file.close()

            if len(lines) == 0:
                print("No students registered.")
            else:
                for line in lines:
                    data = line.split(",")
                    print("ID:", data[0],
                          "Name:", data[1],
                          "Room:", data[2])

        elif choice == "3":
            search_id = input("Enter Student ID to search: ")

            file = open(STUDENT_FILE, "r")
            lines = file.readlines()
            file.close()

            for line in lines:
                data = line.split(",")
                if data[0] == search_id.upper():
                    print("\nStudent Found")
                    print("ID:", data[0])
                    print("Name:", data[1])
                    print("Room:", data[2])
                    break
            else:
                print("Student not found.")

        elif choice == "4":
            break
        else:
            print("Invalid choice.")


def room_management():
    while True:
        print("\n--- ROOM MANAGEMENT ---")
        print("1. Check Room Availability")
        print("2. Allocate Room")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            file = open(ROOM_FILE, "r")
            lines = file.readlines()
            file.close()

            print("\n--- ROOM AVAILABILITY ---")
            for line in lines:
                data = line.split(",")
                room = data[0]
                capacity = int(data[1])
                occupied = int(data[2])
                available = capacity - occupied

                if available == 0:
                    print("Room", room, "-> FULL")
                else:
                    print("Room", room, "->", available, "BED(S) AVAILABLE")

        elif choice == "2":
            student_id = input("Enter Student ID: ")

            file = open(STUDENT_FILE, "r")
            student_lines = file.readlines()
            file.close()

            for line in student_lines:
                data = line.split(",")
                if data[0] == student_id:
                    print("Student found.")

                    room_file = open(ROOM_FILE, "r")
                    room_lines = room_file.readlines()
                    room_file.close()

                    for room_line in room_lines:
                        room_data = room_line.split(",")
                        room = room_data[0]
                        capacity = int(room_data[1])
                        occupied = int(room_data[2])
                        available = capacity - occupied

                        if available > 0:
                            print("Room", room,
                                  "allocated to Student",
                                  student_id)
                            break
                    break
            else:
                print("Student not found.")

        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def complaint_management():
    while True:
        print("\n--- COMPLAINT MANAGEMENT ---")
        print("1. Register Complaint")
        print("2. View Complaints")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Enter Student ID: ")
            complaint = input("Enter Complaint: ")

            print("1. High")
            print("2. Medium")
            print("3. Low")

            priority_choice = input("Select Priority: ")

            if priority_choice == "1":
                priority = "High"
            elif priority_choice == "2":
                priority = "Medium"
            elif priority_choice == "3":
                priority = "Low"
            else:
                priority = "Medium"

            file = open(COMPLAINT_FILE, "a")
            file.write(
                student_id + "," + complaint + "," +
                priority + ",Pending\n"
            )
            file.close()

            print("Complaint registered successfully.")

        elif choice == "2":
            file = open(COMPLAINT_FILE, "r")
            lines = file.readlines()
            file.close()

            print("\n--- COMPLAINTS ---")
            if len(lines) == 0:
                print("No complaints registered.")
            else:
                for line in lines:
                    data = line.split(",")
                    print("Student:", data[0])
                    print("Complaint:", data[1])
                    print("Priority:", data[2])
                    print("Status:", data[3][:-1])

        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def fee_management():
    while True:
        print("\n--- FEE MANAGEMENT ---")
        print("1. Update Fee Status")
        print("2. View Fee Status")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Enter Student ID: ")

            print("1. Paid")
            print("2. Pending")

            fee_choice = input("Enter fee status: ")

            if fee_choice == "1":
                status = "Paid"
            elif fee_choice == "2":
                status = "Pending"
            else:
                print("Invalid choice.")
                continue

            file = open(FEE_FILE, "r")
            lines = file.readlines()
            file.close()

            for line in lines:
                data = line.split(",")
                if data[0] == student_id:
                    print("Student:", student_id)
                    print("Current Fee Status:", data[1][:-1])
                    print("New Fee Status:", status)
                    break
            else:
                print("Student fee record not found.")

        elif choice == "2":
            print("\n--- FEE STATUS ---")

            file = open(FEE_FILE, "r")
            lines = file.readlines()
            file.close()

            if len(lines) == 0:
                print("No fee records available.")
            else:
                for line in lines:
                    data = line.split(",")
                    print("Student:", data[0],
                          "Fee Status:", data[1][:-1])

        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def reports():
    print("\n--- HOSTEL ANALYSIS & REPORTS ---")

    file = open(ROOM_FILE, "r")
    room_lines = file.readlines()
    file.close()

    total_rooms = 0
    total_capacity = 0
    total_occupied = 0

    for line in room_lines:
        data = line.split(",")
        total_rooms = total_rooms + 1
        capacity = int(data[1])
        occupied = int(data[2])
        total_capacity = total_capacity + capacity
        total_occupied = total_occupied + occupied

    available_beds = total_capacity - total_occupied

    print("Total Rooms:", total_rooms)
    print("Total Capacity:", total_capacity)
    print("Occupied Beds:", total_occupied)
    print("Available Beds:", available_beds)

    if total_capacity > 0:
        occupancy = (total_occupied / total_capacity) * 100
        print("Occupancy:", occupancy, "%")

    file = open(STUDENT_FILE, "r")
    student_lines = file.readlines()
    file.close()
    print("Registered Students:", len(student_lines))

    file = open(COMPLAINT_FILE, "r")
    complaint_lines = file.readlines()
    file.close()
    print("Total Complaints:", len(complaint_lines))

    file = open(FEE_FILE, "r")
    fee_lines = file.readlines()
    file.close()

    paid = 0
    pending = 0

    for line in fee_lines:
        data = line.split(",")
        if data[1] == "Paid\n":
            paid = paid + 1
        elif data[1] == "Pending\n":
            pending = pending + 1

    print("Paid Fees:", paid)
    print("Pending Fees:", pending)


create_files()

while True:
    print("\n========================================")
    print("       COLLEGE HOSTEL MANAGEMENT")
    print("========================================")
    print("1. Student Management")
    print("2. Room Management")
    print("3. Complaint Management")
    print("4. Fee Management")
    print("5. Reports")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_management()
    elif choice == "2":
        room_management()
    elif choice == "3":
        complaint_management()
    elif choice == "4":
        fee_management()
    elif choice == "5":
        reports()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
