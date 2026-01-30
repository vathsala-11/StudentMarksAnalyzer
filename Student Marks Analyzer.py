class StudentMarksAnalyzer:
    def __init__(self):
        self.marks = []

    def add_marks(self, n):
        for i in range(n):
            mark = float(input(f"Enter marks of student {i+1}: "))
            self.marks.append(mark)

    def calculate_total(self):
        return sum(self.marks)

    def calculate_average(self):
        return self.calculate_total() / len(self.marks)

    def highest_marks(self):
        return max(self.marks)

    def lowest_marks(self):
        return min(self.marks)

    def show_grades(self):
        print("\nGrades:")
        for mark in self.marks:
            if mark >= 90:
                print(mark, "→ Grade A")
            elif mark >= 75:
                print(mark, "→ Grade B")
            elif mark >= 60:
                print(mark, "→ Grade C")
            else:
                print(mark, "→ Fail")

    def display_analysis(self):
        print("\n--- Marks Analysis ---")
        print("Marks:", self.marks)
        print("Total Marks:", self.calculate_total())
        print("Average Marks:", round(self.calculate_average(), 2))
        print("Highest Marks:", self.highest_marks())
        print("Lowest Marks:", self.lowest_marks())


# Main Program
analyzer = StudentMarksAnalyzer()

n = int(input("Enter number of students: "))
analyzer.add_marks(n)
analyzer.display_analysis()
analyzer.show_grades()