"""P31: Refactor grading logic into reusable functions."""
def validate_marks(marks):
    if not 0 <= marks <= 100: raise ValueError("Marks must be between 0 and 100.")
def calculate_grade(marks):
    validate_marks(marks)
    if marks>=90:return "A"
    if marks>=80:return "B"
    if marks>=70:return "C"
    if marks>=60:return "D"
    return "F"
if __name__=="__main__":
    score=float(input("Enter marks: "))
    print("Grade:",calculate_grade(score))
