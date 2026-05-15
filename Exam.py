# Exam checker

attendance = float(input("Enter attendance percentage: "))
fees_paid = input("Are fees paid? (yes/no): ").lower()

# Attendance

if attendance > 75 and fees_paid == "yes":
    print("You are eligible to take the exam. Good luck! ")
elif attendance <= 75 and fees_paid == "no":
    print("You are not eligible. Reason: Attendance is below 75% and fees are not paid.")
elif attendance <= 75:
    print("You are not eligible. Reason: Attendance is below 75%.")
elif fees_paid == "no":
    print("You are not eligible. Reason: Fees have not been paid.")