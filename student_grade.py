class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "Fail"


class GradeManager:
    def __init__(self):
        self.students = {}

    def add_student(self):
        name = input("Enter student name: ").strip()
        if name in self.students:
            print("Student already exists ")
            return

        try:
            marks = list(map(int, input("Enter marks (space separated): ").split()))
            if not marks or any(m < 0 or m > 100 for m in marks):
                raise ValueError
        except ValueError:
            print("Invalid marks input ")
            return

        self.students[name] = Student(name, marks)
        print("Student added successfully ")

    def display_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\nName\tAverage\tGrade")
        print("-" * 25)
        for student in self.students.values():
            print(f"{student.name}\t{student.average():.2f}\t{student.grade()}")

    def show_topper(self):
        if not self.students:
            print("No data available.")
            return

        topper = max(self.students.values(), key=lambda s: s.average())
        print(f"Topper: {topper.name} ({topper.average():.2f}) ")

    def menu(self):
        while True:
            print("""
1. Add Student
2. Display All Students
3. Show Topper
4. Exit
""")
            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.display_students()
            elif choice == "3":
                self.show_topper()
            elif choice == "4":
                print("Exiting program ")
                break
            else:
                print("Invalid choice ")


if __name__ == "__main__":
    app = GradeManager()
    app.menu()
