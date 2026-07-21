# Student Record System

file = "students.txt"


# Add Student
def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll No: ")
    marks = input("Enter Marks: ")

    f = open(file, "a")
    f.write(name + "," + roll + "," + marks + "\n")
    f.close()

    print("Student Added Successfully")


# View Students
def view_student():
    try:
        f = open(file, "r")
        data = f.readlines()

        if len(data) == 0:
            print("No Records Found")
        else:
            print("\nStudent Records")
            for i in data:
                print(i.strip())

        f.close()

    except:
        print("File Not Found")


# Search Student
def search_student():
    roll = input("Enter Roll No to Search: ")

    found = False

    f = open(file, "r")

    for i in f:
        data = i.strip().split(",")

        if data[1] == roll:
            print("Student Found")
            print("Name :", data[0])
            print("Roll :", data[1])
            print("Marks:", data[2])
            found = True

    f.close()

    if found == False:
        print("Student Not Found")


# Update Marks
def update_marks():
    roll = input("Enter Roll No: ")
    new_marks = input("Enter New Marks: ")

    f = open(file, "r")
    data = f.readlines()
    f.close()

    f = open(file, "w")

    found = False

    for i in data:
        d = i.strip().split(",")

        if d[1] == roll:
            d[2] = new_marks
            found = True

        f.write(d[0] + "," + d[1] + "," + d[2] + "\n")

    f.close()

    if found:
        print("Marks Updated")
    else:
        print("Student Not Found")


# Delete Student
def delete_student():
    ch = input("Delete by Name or Roll (name/roll): ")

    value = input("Enter Value: ")

    f = open(file, "r")
    data = f.readlines()
    f.close()

    f = open(file, "w")

    found = False

    for i in data:
        d = i.strip().split(",")

        if (ch == "name" and d[0] == value) or (ch == "roll" and d[1] == value):
            found = True
            continue

        f.write(i)

    f.close()

    if found:
        print("Record Deleted")
    else:
        print("Record Not Found")


# Sort by Marks
def sort_marks():
    f = open(file, "r")
    data = []

    for i in f:
        d = i.strip().split(",")
        data.append(d)

    f.close()

    data.sort(key=lambda x: int(x[2]), reverse=True)

    print("\nSorted by Marks")

    for i in data:
        print(i[0], i[1], i[2])


# Marks Greater than 75
def above_75():
    f = open(file, "r")

    print("\nStudents with Marks Greater than 75")

    for i in f:
        d = i.strip().split(",")

        if int(d[2]) > 75:
            print(d[0], d[1], d[2])

    f.close()


# Export Top 3 Students
def top_three():
    f = open(file, "r")
    data = []

    for i in f:
        d = i.strip().split(",")
        data.append(d)

    f.close()

    data.sort(key=lambda x: int(x[2]), reverse=True)

    f = open("top3.txt", "w")

    for i in data[:3]:
        f.write(i[0] + "," + i[1] + "," + i[2] + "\n")

    f.close()

    print("Top 3 Students Saved in top3.txt")


# Backup
def backup():
    f = open(file, "r")
    data = f.read()
    f.close()

    b = open("backup.txt", "w")
    b.write(data)
    b.close()

    print("Backup Created")


# Count Students
def count_marks():
    f = open(file, "r")

    high = 0
    fail = 0

    for i in f:
        d = i.strip().split(",")

        if int(d[2]) > 90:
            high += 1

        if int(d[2]) < 35:
            fail += 1

    f.close()

    print("Students Above 90 :", high)
    print("Students Below 35 :", fail)


# Menu
while True:

    print("\n------ Student Record System ------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Sort by Marks")
    print("7. Students Above 75")
    print("8. Export Top 3")
    print("9. Backup")
    print("10. Count Above 90 and Below 35")
    print("11. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_student()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_marks()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        sort_marks()

    elif choice == "7":
        above_75()

    elif choice == "8":
        top_three()

    elif choice == "9":
        backup()

    elif choice == "10":
        count_marks()

    elif choice == "11":
        print("Program End")
        break

    else:
        print("Wrong Choice")