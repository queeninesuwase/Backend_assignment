
def calc_average(backend_marks,frontend_marks,design_marks):
    total = backend_marks + frontend_marks + design_marks
    average = (total/3)
    return average

def grade(average):
    if average >=80:
        return "A"
    elif average >=70 and average <=79:
        return "B"

    elif average >=60 and average <=69:
        return "C"

    elif average >=50 and average <=59:
        return "D"

    else:
        return "E"

def student_report(name,backend,frontend,design):
    average_mark = calc_average(backend_marks,frontend_marks,design_marks)
    student_grade= grade(average_mark)

    report = {
        'Name':name,
        'Backend':backend,
        'Frontend':frontend,
        'Design':design,
        'Average':average_mark,
        'Grade':student_grade
    }

    return report

student_name = input("Enter student name:")
backend_marks = int(input("Enter Backend marks:"))
frontend_marks = int(input("Enter Frontend marks:"))
design_marks = int(input("Enter Design marks:"))

report = student_report(student_name, backend_marks,frontend_marks,design_marks)
print(report)