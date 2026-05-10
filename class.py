#4.
#Student Resource Portal

username = input("Enter your username :")
password = input("Enter your password :")
if username =='admin'and password=='ad123':
    print("Access Granted:Faculty Dashboard.")
elif username=='student' and password=='st2026':
    print("Access Granted:Notes and Practice Qestions.")
else:
    print("Invalid Credentials. Please try again.")


#5.
#Traffic Light System

traffic_light_color = input("Traffic Light Color :")
if traffic_light_color=='red':
    print("Stop.")
elif traffic_light_color=='yellow':
    print("Get Ready.")
elif traffic_light_color=='green':
    print("Go.")
else:
    print("Error:Invalid Color.")


#6.
season_number = int(input("Enter a season number(1-4) :"))
match season_number:
    case 1:
        print("spring")
    case 2:
        print("summer")
    case 3:
        print("autumn")
    case 4:
        print("winter")
    case _: print("unknown")


#7.
#Bank Loan Approval System

age = int(input("Enter your age (21-60): "))
monthly_income = int(input("Enter your monthly income: "))
credit_score = int(input("Enter credit score: "))
approved = True
if age <= 21 or age >= 60:
    print("Age qualification didn't match.")
    approved = False
if monthly_income <= 30000:
    print("Income not enough.")
    approved = False
if credit_score <= 700:
    print("Credit score is not enough.")
    approved = False
if approved:
    print("Bank loan approved.")



#8.
#Ticket bookng system
age = int(input("Age :"))
membership_card = input("Do you have a membership card?(Yes/No) :")
if age<=12:
    print("Ticket card is free for you.")
elif 12<=age<=60:
    if membership_card == 'Yes':
        print("Ticket price for you is Rs.150.")
    else:
        print("Ticket price for you is Rs.200.")
elif age>=60:
    print("Ticket price for you is Rs.100(Senior discount included). ")

else:
    print("Age is invalid.")




#9.
salary = float(input("Salary :"))
years_of_service = int(input("Years of service :"))
if years_of_service > 5:
    bonus = 0.05 * salary
    print("Net bonus amount is 5% * salary =",bonus)
else:
    print("Net bonus amount is 0.")


#10.
radius = float(input("Radius of a circle :"))
area = 3.14 * radius * radius                       #(pi = 3.14)
print("Area of a circle is :",area)



#11.
age = int(input("Age: "))
gender = input("Gender (M/F): ")
num_of_days = int(input("Number of days worked: "))
if age >= 18 and age < 30:
    if gender == 'M':
        wage = 700
    elif gender == 'F':
        wage = 750
    else:
        print("Invalid gender")

elif age >= 30 and age <= 40:
    if gender == 'M':
        wage = 800
    elif gender == 'F':
        wage = 850
    else:
        print("Invalid gender")

else:
    print("Age not eligible")

if ((gender == 'M' or gender == 'F') and (age >= 18 and age <= 40)):
    total_wages = wage * num_of_days
    print("Total wages =", total_wages)



#12.
number = int(input("Enter a number: "))
if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
 print(number)



#13.
electricity_usage = int(input("Electricity usage(in units): "))
if electricity_usage < 100:
    bill = electricity_usage * 5

elif 100 <=electricity_usage <= 300:
    bill = (100 * 5) + ((electricity_usage - 100) * 8)

elif electricity_usage>= 300:
    bill = (100 * 5) + (200 * 8) + ((electricity_usage - 300) * 10)
else:
    print("Invalid.")

print("Electricity bill =", bill)
        


#14.
player1 = input("Player 1 (rock/paper/scissors): ")
player2 = input("Player 2 (rock/paper/scissors): ")
if player1 == player2:
    print("It's a tie.")
elif (player1 == "scissors" and player2 == "paper") or \
     (player1 == "paper" and player2 == "rock") or \
     (player1 == "rock" and player2 == "scissors"):
    print("Player 1 wins.")
elif (player2 == "scissors" and player1 == "paper") or \
     (player2 == "paper" and player1 == "rock") or \
     (player2 == "rock" and player1 == "scissors"):
    print("Player 2 wins.")

else:
    print("Invalid move.")



#15.
number = int(input("Enter a number: "))
if number > 0:
    if number % 2 == 0:
        print("Positive Even Number")
    else:
        print("Positive Odd Number")
else:
    print("Number isn't positive.")



#16.
amount = float(input("Enter purchase amount: "))
member = input("Are you a member? (yes/no): ")

if amount > 1000:        
    if member == "yes": #(20% discount)
        final_amount = amount - (amount * 20 / 100)
    elif member == "No":  #(10% discount)
        final_amount = amount - (amount * 10 / 100)
else:
    final_amount = amount
print("Final amount =", final_amount)



#17.
#Relative gravity of planets:
#Mercury : 0.38
#Venus : 0.91
#Mars : 0.38
#Jupiter : 2.53
#saturn : 1.02
#Uranus : 0.89 
#Neptune : 1.14

earth_weight = float(input("Enter your weight on Earth :"))
planet_num = int(input("Enter planet number :"))
if planet_num == 1:
    weight = earth_weight * 0.38
    print("Weight on Mercury =", weight)
elif planet_num == 2:
    weight = earth_weight * 0.91
    print("Weight on Venus =", weight)
elif planet_num == 3:
    weight = earth_weight * 0.38
    print("Weight on Mars =", weight)
elif planet_num == 4:
    weight = earth_weight * 2.53
    print("Weight on Jupiter =", weight)
elif planet_num == 5:
    weight = earth_weight * 1.07
    print("Weight on Saturn =", weight)
elif planet_num == 6:
    weight = earth_weight * 0.89
    print("Weight on Uranus =", weight)
elif planet_num == 7:
    weight = earth_weight * 1.14
    print("Weight on Neptune =", weight)

else:
    print("Invalid planet number")



#18.
sub1 = float(input("Enter marks of subject 1: "))
sub2 = float(input("Enter marks of subject 2: "))
sub3 = float(input("Enter marks of subject 3: "))
sub4 = float(input("Enter marks of subject 4: "))

total_marks = sub1 + sub2 + sub3 + sub4
percentage = total_marks / 4
print("Total marks =", total_marks)
print("Percentage =", percentage)
if percentage > 70:
    print("grade = 'Distinction'")
elif percentage > 60:
    print("grade = 'First' ")
elif percentage > 40:
   print ("grade = 'pass'")

else:
    print("grade = 'Fail' ")



#19.
#ATM Card working mechanism
is_valid = True
balance = 5000
correct_pin = 123

pin = int(input("Enter ATM PIN: "))
if is_valid and pin == correct_pin:
    print("1. Withdraw")
    print("2. Check Balance")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance = balance - amount
            print("Remaining balance =", balance)
        else:
            print("Insufficient balance")
    elif choice == 2:
        print("Current balance =", balance)
    elif choice == 3:
        print("Thank you for visiting")

    else:
        print("Invalid option")

else:
    print("Wrong PIN")



#20.
#Text based adventorous game
print("WELCOME TO THE MAGIC FOREST")
direction=input("Choose your direction(North/South) :")
if direction == "North":
    choice2 = input("Choose your path (Cross the river/Follow the path) : ")
    if choice2 == "Follow the path":
        creature = input("Choose the creature (Fairy/Ogre/Elf) : ")

        if creature =="Elf" :
            print("YOU WIN")
        elif creature =="Fairy" :
            print("GAME OVER")
        elif creature =="Ogre" :
            print("Invalid choice. END")
            print("GAME OVER")
        else:
            print("Invalid input")

    elif choice2 == "Cross the river":
        print("Cross the river. END")
        print("GAME OVER")

    else:
        print("Invalid input")

elif direction == "South":
    print("South. END")
    print("GAME OVER")

else:
    print("Invalid input")




#21.
floor = int(input("Floor number (0-10): "))

if floor <= 0 or floor >= 10:
    print("INVALID FLOOR.")

else:
    weight = float(input("Total weight in lift (in kg): "))
    if weight >= 500:
        print("OVERWEIGHT! LIFT CANNOT MOVE.")

    else:
        door = input("Door status:(Open/close): ")

        # Stage 3: Door status
        if door == "Open":
            print("ELEVATOR MOTION ACTIVATED.")

        else:
            print("WARNING! CLOSE THE DOOR.")




#22.
first_name = input("First name :")
last_name = input("Last name :")
email1 = input("Email address :")
email2 = input("Re-enter email address :")
password = input("New password :")
if first_name == "" or not first_name.isalpha():
    print("Invalid first name")
elif last_name == "" or not last_name.isalpha():
    print("Invalid last name")
elif "@" not in email1 or "." not in email1:
    print("Invalid email address")
elif email1 != email2:
    print("Emails do not match")
elif len(password) < 6:
    print("Password must be at least 6 characters")
else:
    print("Account created successfully!")







