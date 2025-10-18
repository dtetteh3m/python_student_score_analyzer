###### Student Score Analyzer
user_input = input("How many students are there in the class: ")
user_input_int = int(user_input)

student_count = 1
student_score = []
above_avg = []
#total_score = sum(student_score)

for i in range(student_count, user_input_int + 1):
    score = input(f"Please enter student {i} score: ")
    score_int = int(score)
    student_score.append(score_int)

def calculate_average_score(avg_score):
    avg_score_final = sum(avg_score) / len(avg_score)
    print(f"Average student score is {avg_score_final}")

def calculate_highest_score(avg_score):
    avg_score.sort()
    print(f"Highest student score is: {avg_score[-1]}")

def calculate_lowest_score(avg_score):
    avg_score.sort()
    print(f"Lowest student score is: {avg_score[0]}")

def calculate_above_average(avg_score):
    avg_score_final_abv = sum(avg_score) / len(avg_score)
    for student in avg_score:
        if student > avg_score_final_abv:
            above_avg.append(student)            
    print(f"Student above total student average score: {len(above_avg)}") 

    
calculate_average_score(student_score)
calculate_highest_score(student_score)
calculate_lowest_score(student_score)
calculate_above_average(student_score)