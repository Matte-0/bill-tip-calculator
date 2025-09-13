print("Welcome to the Dumb tip calculator!")
bill = float(input("What was the total bill?\n$"))
tip = int(input("What percentage tip would you like to give? (10, 12, 15)\n"))
people = int(input("How many people to split the bill?\n"))
tip_as_percent = tip / 100
total_tip_amount = bill * tip_as_percent
total_bill_amount = bill + total_tip_amount
bill_per_person = total_bill_amount / people
total_bill_person = round(bill_per_person, 2)
print("each person should pay:", total_bill_person)