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
    def subject_averages(self):
        sub_avg=np.mean(self.score_matrix(),axis=0)
        return sub_avg
    def subject_max(self):
        sub_max=np.max(self.score_matrix(),axis=0)
        return sub_max

if __name__=="__main__":
    classroom=Classroom(load_students('data/students.csv'))
    print (len(classroom))
    print(classroom.score_matrix())
    for subject,average in zip(classroom.SUBJECTS,classroom.subject_averages()):
        print(f"{subject}: {average:.2f}")
    for subject,max in zip(classroom.SUBJECTS,classroom.subject_max()):
        print(f"{subject}: {max:.2f}")
