from models import Student
from utils import log
import csv
import json
import os
def read_file(path):
    try:
        with open (path) as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                yield row
    except FileNotFoundError:
        print("File not found")
@log
def load_students(path):
    students = []
    for line_num,row in enumerate(read_file(path),start=2):
        try:
            students.append(Student.from_row(row))
        except (ValueError, TypeError) as e:
            print(f"skipping line {line_num}:{e}")
    return students
def save_report(data,path):
    dict_data=[]
    for single in data:
        x={
            "id": single.id,
            "name": single.name,
            "average": single.average,
            "grade": Student.letter_grade(single.average),
        }
        dict_data.append(x)
    os.makedirs(path,exist_ok=True)
    with open (f'{path}/report.json','w') as f:
        json.dump(dict_data,f,indent=2)
    print(f"created a '{path}' folder that contains dict data")

if __name__ == '__main__':
    loader=load_students('data/students.csv')
    for valid_student in loader:
        print(valid_student)
    save_report(loader,'reports')
