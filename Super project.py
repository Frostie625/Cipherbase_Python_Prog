print("Welcome to Daily Life Assistant")
# LOGIN SYSTEM
password = "frostie"
passkey = input("Input the password  \n")
if passkey == "frostie":
    print("Login successful ")
    print("What would like to do ")
    print("Check whether you can vote , type [1]")
    print("Check your exam grade , type [2]")
    print("Calculate your perimeter , type [3]")
    print("Check whether a number is odd or even ️, type [4]")
    print("Check whether you have been drinking enough water , type [5] ")
    print("Check your driving speed, type [6]")
    print("Use a TIP CALCULATOR , type [7]")
    print("Use a Money Goal Tracker , type [8]")
    ans = input("")
    if ans == "1":
        print("Okay let's begin")
        print("Welcome to Voting  verifier")
        print("My job is to help you check is you can vote  or not ")
        print("What is your age")
        age = int(input(""))
        years = 18 - age
        if age >= 18:
            print("Congratulations you can vote ")
        else:
            print("Sorry you are not permitted to vote at this age ")
            print(f"You still have to wait for {years} before you can vote")
    elif ans == "2":
        print("Okay let's proceed")
        print("]==Welcome to School Grade Checker ==[")
        score = float(input("What is your score?\n"))
        if score >= 90:
            print("Grade A ")
        elif score >= 70:
            print("Grade B ")
        elif score >= 50:
            print("Grade C ")
        else:
            print("Fail ")
    elif ans == "3":
        print("Okay let's do this")
        # Perimeter Calculator
        print("===[Welcome to perimeter calculator ]===")
        print("My job is to help you calculate the perimeter of your land")
        p = float(input("Kindly input your length\n "))
        w = float(input("And your width\n"))
        cal = p + w
        calc = cal * 2
        print(calc)
    elif ans == "4":
        print("Welcome to Odd or Even Number Checker  ")
        number = float(input("What is the number\n"))
        if number % 2 == 0:
            print("Even number ")
        else:
            print("Odd number ")
    elif ans == "5":
        print("==--==Welcome to Body Water Checker ==--==")
        goals = float(input("What is your goal \n"))
        cups = float(input("Kindly input the amount of cups you have already drank\n"))
        remainder = goals - cups

        if cups >= goals:
            print("Congratulations you passed your goal ")

        else:
            print("Aww! you haven't passed your goal ")
            print(f"You still have {remainder} cups left to drink ")
    elif ans == "6":
        print("===Welcome to speed_checker ===")
        print("Our job is to help you calculate your driving speed Kindly input the following\n")
        D = float(input("please enter your distance covered!\n"))
        T = float(input("enter the time spend during the journey\n"))
        speeed_checker = D / T
        print(speeed_checker)
    elif ans == "7":
        print("Welcome to the tip calculator! ")
        bill = float(input("What was the total bill? $ \n"))
        tip = int(input("What percentage tip would you like to give? 10 12 15\n "))
        people = int(input("How many people to split the bill?\n "))
        tip_as_percent = tip / 100
        total_tip_amount = bill * tip_as_percent
        total_bill = bill + total_tip_amount
        bill_per_person = total_bill / people
        final_amount = round(bill_per_person, 2)
        print(f"Each person should pay: ${final_amount} ")
    else:
        print("==-==Welcome to Money Goal Tracker==-==")
        print("Kindly input your savings goal")
        goals = float(input(""))
        print("Kindly input the amount of money already saved")
        saves = float(input(""))
        print("Kindly input your weekly savings")
        week = float(input(""))
        remaining = (goals - saves)
        weak = float((goals / week))
        print(f"The amount remaining for you to achieve your goal is {remaining}")
        print(f"You will need to save for {weak} weeks")
else:
    print("Wrong password ")
    print("Kindly try again later")




























