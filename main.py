class StudentProfile:

    # Class variables
    platform = "KodNest"
    total_students = 0

    # Constructor
    def __init__(self, student_id, name, branch, score):
        self.student_id = student_id
        self.name = name
        self.branch = branch
        self.__score = score

        StudentProfile.total_students += 1

    # Property getter
    @property
    def score(self):
        return self.__score

    # Property setter
    @score.setter
    def score(self, new_score):

        if StudentProfile.is_valid_score(new_score):
            self.__score = new_score
        else:
            print("Invalid score. Score must be between 0 and 100.")

    # Static method
    @staticmethod
    def is_valid_score(score):

        if 0 <= score <= 100:
            return True
        else:
            return False

    # Static method
    @staticmethod
    def normalize_name(name):

        return name.strip().title()

    # Instance method
    def get_placement_status(self):

        if 80 <= self.score <= 100:
            return "Placement Ready"

        elif 60 <= self.score <= 79:
            return "Needs More Practice"

        else:
            return "Not Ready"

    # Instance method
    def display_profile(self):

        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Branch:", self.branch)
        print("Mock Score:", self.score)
        print("Placement Status:", self.get_placement_status())
        print("Platform:", StudentProfile.platform)
        print()

    # Alternative constructor
    @classmethod
    def from_string(cls, data):

        parts = data.split(",")

        student_id = parts[0].strip()
        name = cls.normalize_name(parts[1])
        branch = parts[2].strip()
        score = int(parts[3].strip())

        return cls(student_id, name, branch, score)

    # Class method
    @classmethod
    def change_platform(cls, new_platform):

        cls.platform = new_platform.strip()

    # Class method
    @classmethod
    def show_total_students(cls):

        print("Total Students:", cls.total_students)


# List to store student objects
students = []


# Main program
while True:

    print("===== Student Placement Tracker =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Score")
    print("4. Change Platform")
    print("5. Show Total Students")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    # Option 1: Add Student
    if choice == "1":

        data = input(
            "Enter student details (StudentID,Name,Branch,Score): "
        ).strip()

        try:

            parts = data.split(",")

            # Check correct number of values
            if len(parts) != 4:
                print("Invalid input. Please enter StudentID,Name,Branch,Score.")
                print()
                continue

            student_id = parts[0].strip()

            # Check duplicate student ID
            found = False

            for student in students:

                if student.student_id == student_id:
                    found = True
                    break

            if found:

                print("Student ID already exists.")

            else:

                score = int(parts[3].strip())

                # Validate score before creating object
                if StudentProfile.is_valid_score(score):

                    student = StudentProfile.from_string(data)

                    students.append(student)

                    print("Student added successfully.")

                else:

                    print(
                        "Invalid score. Score must be between 0 and 100."
                    )

        except ValueError:

            print("Invalid score. Please enter a number.")

        print()

    # Option 2: Display All Students
    elif choice == "2":

        if len(students) == 0:

            print("No students found.")

        else:

            for student in students:
                student.display_profile()

        print()

    # Option 3: Update Student Score
    elif choice == "3":

        student_id = input("Enter Student ID: ").strip()

        try:

            new_score = int(input("Enter New Score: ").strip())

            found = False

            for student in students:

                if student.student_id == student_id:

                    found = True

                    # Check score before updating
                    if StudentProfile.is_valid_score(new_score):

                        # Update using property
                        student.score = new_score

                        print("Score updated successfully.")
                        print("Updated Score:", student.score)
                        print(
                            "Updated Status:",
                            student.get_placement_status()
                        )

                    else:

                        print(
                            "Invalid score. Score must be between 0 and 100."
                        )

                    break

            if found == False:

                print("Student not found.")

        except ValueError:

            print("Invalid score. Please enter a number.")

        print()

    # Option 4: Change Platform
    elif choice == "4":

        new_platform = input(
            "Enter the new platform name: "
        ).strip()

        StudentProfile.change_platform(new_platform)

        print("Platform changed successfully.")
        print()

    # Option 5: Show Total Students
    elif choice == "5":

        StudentProfile.show_total_students()
        print()

    # Option 6: Exit
    elif choice == "6":

        print(
            "Thank you for using the Student Placement Tracker."
        )

        break

    # Invalid choice
    else:

        print(
            "Invalid choice. Please select an option from 1 to 6."
        )
        print()