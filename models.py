import csv 
class StudentRecord:

    def __init__(self,name,age,hours_studied,attendance,score):
    
        self.name= name
        self.age=age
        self.hours_studied=hours_studied
        self.attendance=attendance
        self.score=score
    def __str__(self):
     return f"{self.name} | Age: {self.age} | Hours Studied: {self.hours_studied} | Attendance: {self.attendance} | Score: {self.score}"
class DataAnalyzer:
    def __init__(self):
        self.records = []
    def add_record(self,record):
        self.records.append(record)
    def load_from_csv(self,filename):
        with open(filename,mode="r",newline="") as file:
            reader =csv.DictReader(file)
            for row in reader:
                student = StudentRecord(
                    row["name"],
                    int(row["age"]),
                    int(row["hours_studied"]),
                    int(row["attendance"]),
                    int(row["score"])
                )
                self.add_record(student)
    def get_average_score(self):
        total = 0

        for record in self.records:
            total += record.score

        return total / len(self.records)
    def get_highest_score(self):
        highest = self.records[0].score

        for record in self.records:
            if record.score > highest:
                highest = record.score

        return highest
    def get_lowest_score(self):
        lowest = self.records[0].score

        for record in self.records:
            if record.score < lowest:
                lowest = record.score

        return lowest
    def get_top_student(self):
        top_student = self.records[0]

        for record in self.records:
            if record.score > top_student.score:
                top_student = record

        return top_student
    def get_students_above_score(self, min_score):
        results = []

        for record in self.records:
            if record.score > min_score:
                results.append(record)

        return results
    def get_student_count(self):
        return len(self.records)
    def get_average_attendance(self):
        total = 0

        for record in self.records:
            total += record.attendance

        return total / len(self.records)
    def get_high_performers(self, min_score, min_attendance):
        results = []

        for record in self.records:
            if record.score > min_score and record.attendance > min_attendance:
                results.append(record)
        return results
    def get_average_hours_studied(self):
        total = 0

        for record in self.records:
            total += record.hours_studied

        return total / len(self.records)
    def get_most_studious_student(self):
        top_student = self.records[0]

        for record in self.records:
            if record.hours_studied > top_student.hours_studied:
                top_student = record

        return top_student
    def get_students_below_average_score(self):
        average = self.get_average_score()
        results = []

        for record in self.records:
            if record.score < average:
                results.append(record)

        return results
    def get_students_with_low_attendance(self, max_attendance):
        results = []

        for record in self.records:
            if record.attendance < max_attendance:
                results.append(record)

        return results
    def get_best_attendance_student(self):
        best_student = self.records[0]

        for record in self.records:
            if record.attendance > best_student.attendance:
                best_student = record

        return best_student
