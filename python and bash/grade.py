def check_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
user_input = input("enter your score :")

user_score = float(user_input)
final_grade = check_grade(user_score)
print(f"score: {user_score} -> Grade: {final_grade}")