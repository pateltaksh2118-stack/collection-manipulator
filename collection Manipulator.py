print("welcome for student data organizer")
students = []
subjects = set()

while True:
    print(
        """
          1. ADD STUDENT DATA
          2. DISPLAY ALL STUDENT DATA
          3. DELETE STUDENT DATA
          4. UPDATE STUDENT INFORMATION
          5. DISPLAY SUBJECT OFFERED
          6. EXIT 
          """
    )

    try:
        choice = int(input("Enter any choice: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if choice == 1:
        s_id = input("Enter student id: ")
        name = input("Enter name: ")
        age = int(input("Enter student age: "))
        dob = input("Enter student birth date: ")
        sub1 = input(
            "Enter student subjects (comma-separated): "
        )
        sub2 = [sub.strip() for sub in sub1.split(",") if sub.strip()]

        subjects.update(sub2)
        grade = input("Enter student grade: ")

        std_info1 = (s_id, dob)

        st_record = {
            "Identity": std_info1,
            "NAME": name,
            "AGE": age,
            "GRADE": grade,
            "DOB": dob,
            "SUBJECT": sub2,
        }

        students.append(st_record)
        print("Student added successfully!")

    elif choice == 2:
        print("--- DISPLAY STUDENT ---")
        if not students:
            print("No student record found.")
        else:
            for s in students:
                s_id, dob = s["Identity"]
                print(f"""
                Student ID: {s_id}
                Student Name: {s['NAME']}
                Date of Birth: {dob}
                Age: {s['AGE']}
                Grade: {s['GRADE']}
                Subjects: {", ".join(s['SUBJECT'])}""")

    elif choice == 3:
        if not students:
            print("No student record found.")
            continue

        s_id = input("Enter student ID to delete: ")
        found = False

        for i, s in enumerate(students):
            if s["Identity"][0] == s_id:
                del students[i]
                print(f"Student ID {s_id} deleted successfully!")
                found = True
                break

        if not found:
            print("Student ID not found.")

    # 4. UPDATE STUDENT INFORMATION
    elif choice == 4:
        print("--- Update Student Information ---")
        if not students:
            print("No student record found.")
            continue

        s_id = input("Enter Student ID to update: ")
        found = False

        for s in students:
            if s["Identity"][0] == s_id:
                found = True
                print("\n1. Student ID (Immutable)")
                print("2. Name")
                print("3. Age")
                print("4. Grade")
                print("5. DOB (Immutable)")
                print("6. Subjects")

                update = int(input("What do you want to update? "))

                if update == 1:
                    print(
                        "Student ID is immutable and cannot be changed."
                    )
                elif update == 2:
                    s["NAME"] = input("Enter new name: ")
                    print("Name updated successfully!")
                elif update == 3:
                    s["AGE"] = int(input("Enter new age: "))
                    print("Age updated successfully!")
                elif update == 4:
                    s["GRADE"] = input("Enter new grade: ")
                    print("Grade updated successfully!")
                elif update == 5:
                    print(
                        "DOB is immutable and cannot be changed."
                    )
                elif update == 6:
                    new_sub_str = input(
                        "Enter new subjects (comma-separated): "
                    )
                    new_subs = [
                        sub.strip()
                        for sub in new_sub_str.split(",")
                        if sub.strip()
                    ]
                    s["SUBJECT"] = new_subs
                    subjects.update(new_subs)
                    print("Subjects updated successfully!")
                else:
                    print("Invalid choice.")
                break

        if not found:
            print("Student ID not found.")

    elif choice == 5:
        print("\n--- Subjects Offered ---")
        if not subjects:
            print("No subjects added yet.")
        else:
            for sub in subjects:
                print(f"- {sub}")

    elif choice == 6:
        print("Thank you for using this student data organizer program!")
        break

    else:
        print("Invalid choice, please select between 1 and 6.")
