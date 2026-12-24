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
    def student_averages(self):
        stud_avg=np.mean(self.score_matrix(),axis=1)
        return stud_avg
    def student_max(self):
        stud_max=np.max(self.score_matrix(),axis=1)
        return stud_max
    def top_student(self):
        top_stud=np.argmax(self.student_averages())
        return self.students[top_stud]
    def hardest_subject(self):
        hardest=np.argmin(self.subject_averages())
        return Classroom.SUBJECTS[hardest]

    def below_average(self):
        avgs = self.student_averages()
        mask = avgs < avgs.mean()
        return [student for student, is_below in zip(self.students, mask) if is_below]

if __name__=="__main__":
    classroom=Classroom(load_students('data/students.csv'))
    print (len(classroom))
    print(classroom.score_matrix())
    print("\ncalculating each subject's average among all student\n")
    for subject,average in zip(classroom.SUBJECTS,classroom.subject_averages()):
        print(f"{subject}: {average:.2f}")
    print("\ncalculating each subject's max among all student\n")
    for subject,highest in zip(classroom.SUBJECTS,classroom.subject_max()):
        print(f"{subject}: {highest:.2f}")
    print("\ncalculating each students average!\n")
    for student,avg in zip(classroom.students,classroom.student_averages()):
        print(f"{student.name} : {avg:.2f}")
    x=classroom.top_student()
    print(x)
    y=classroom.hardest_subject()
    print(y)
    for i in classroom.below_average():
        print(i)
