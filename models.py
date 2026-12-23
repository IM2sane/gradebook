import numpy as np
import csv


class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if type(value) is not str or value == "":
            raise TypeError("name must be a valid string input")
        else:
            self._name = value


class Student(Person):
    def __init__(self, id, name, scores):
        super().__init__(name)
        self.scores = np.array(scores)
        self.id = id

    @property
    def average(self):
        return self.scores.mean()

    def __str__(self):
        return f"{self.name} ({self.id}) - {self.average:.2f}({Student.letter_grade(self.average)})"

    def __eq__(self, other):
        return self.id == other.id

    def __lt__(self, other):
        return self.average < other.average

    @staticmethod
    def letter_grade(avg):
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    @classmethod
    def create_students(cls):
        with open('data/students.csv', 'r') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                scores = [int(x) for x in row[2:]]
                yield cls(int(row[0]), row[1], scores)


if __name__ == "__main__":
    a = Student(1, "Abel", [78, 65, 88, 92])
    n = Student(2, "Nahom", [93, 69, 76, 98])
    b = Student(3, "Baba", [88, 85, 88, 92])
    print(n < b)
    print(a < n)
    for student in sorted([a, b, n], reverse=True):
        print(student)
    for s in Student.create_students():
        print(s)
