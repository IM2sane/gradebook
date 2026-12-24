from storage import load_students
import numpy as np
class Classroom:
    SUBJECTS=["math", "physics", "english", "programming"]
    def __init__(self,students):
        self.students=students
    def __len__(self):
        return len(self.students)
    def score_matrix(self):
        score_matrix=[]
        for student in self.students:
            score_matrix.append(student.scores)
        return np.array(score_matrix)

if __name__=="__main__":
    classroom=Classroom(load_students('data/students.csv'))
    print (len(classroom))
    print(classroom.score_matrix())
