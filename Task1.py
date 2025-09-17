student_data = {'Avinash':300,
                'Ravi':400,
                'Ashley':500,
                'vijay':200}

student_name = input("Enter your name: ")

if student_name in student_data:
        print(student_name , "marks :" , student_data[student_name])

else:
        print("student not found")
