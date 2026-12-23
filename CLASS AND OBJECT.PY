class student_data:
    def student_details(self):
        self.student_id = int(input("enter the id:"))
        self.student_name = input("enter the name:")
        self.student_rollno = int(input("enter the rollno:"))
        self.tamil_subject = int(input("enter the tamil_subject_marks:"))
        self.english_subject = int(input("enter the english_subject_marks:"))
        self.maths_subject = int(input("enter the maths_subject_marks:"))
        self.science_subject = int(input("enter the science_subject_marks:"))
        self.social_subject = int(input("enter the social_subject_marks:"))

    def calculate(self):
        self.total_marks = (self.tamil_subject +
                            self.english_subject +
                            self.maths_subject +
                            self.science_subject +
                            self.social_subject)
        self.average_marks = self.total_marks / 5


    def display_student_details(self):
        print("student_id",self.student_id,
              "student_name",self.student_name,
              "student_rollno",self.student_rollno,
              "tamil_subject",self.tamil_subject,
              "english_subject",self.english_subject,
              "maths_subject",self.maths_subject,
              "science_subject",self.science_subject,
              "social_subject",self.social_subject,
              "total_marks",self.total_marks,
              "average_marks",self.average_marks)


student_01 = student_data()

student_01.student_details()

student_01.calculate()

student_01.display_student_details()
