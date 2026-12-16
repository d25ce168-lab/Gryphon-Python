class FeesPendingError(Exception):
    pass

class AttendanceShortageError(Exception):
    pass

try:
    fees_pending = input("Are your fees pending? (yes/no): ").lower()
    attendance = float(input("Enter your attendance percentage: "))

    if fees_pending == "yes":
        raise FeesPendingError("Please clear your pending fees!")

    if attendance < 75:
        raise AttendanceShortageError(
            "Attendance must be at least 75%!"
        )

    print("You are eligible for the examination.")

except FeesPendingError as e:
    print("Eligibility Error:", e)

except AttendanceShortageError as e:
    print("Eligibility Error:", e)

except ValueError:
    print("Invalid attendance input!")

finally:
    print("Exam eligibility checking completed.")