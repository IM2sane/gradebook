from models import Student
import csv
def read_file(path):
    try:
        with open (path) as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                yield row
    except FileNotFoundError:
        print("File not found")
def load_students(path):
    students = []
    for line_num,row in enumerate(read_file(path),start=2):
        try:
            students.append(Student.from_row(row))
        except (ValueError, TypeError) as e:
            print(f"skipping line {line_num}:{e}")
    return students
if __name__ == '__main__':
    loader=load_students('data/students.csv')
    for valid_student in loader:
        print(valid_student)
