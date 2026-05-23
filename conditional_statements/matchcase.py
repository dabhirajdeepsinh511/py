# a  = int(input("entre your number between 1 to 7: "))

# match(a):
#     case 1 :
#         print("Monday")
#     case 2:
#         print("Tuseday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:
#         print("Friday")
#     case 6:
#         print("Saturday")
#     case 7:
#         print("Sunday")
#     case _:
#         print("Please choose between 1 to 7")


#grade checking

# Z = input("enter your grade :")

# match(Z):

#     case 'A':
#         print("Exellent")
#     case 'B':
#         print("Good")
#     case 'C':
#         print("Pass")
#     case'D':
#         print("Fail")


#calculator

# a = int(input("Enter your Value 1: "))
# b = int(input("Enter your Value 2: "))
# c = (input("Enter your operator: "))
# match(c):
#     case '+':
#         print(a + b)
#     case'-':
#         print(a-b)
#     case'*':
#         print(a*b)
#     case'/':
#         print(a/b)  
#     case _:
#         print("please choose: +,-,*,/")



# amount withdrawal

# a= int(input("Enter your amount: "))

# match(a<=5000):
#     case 1:
#         print("processing")
#     case _:
#         print("Your daily limit is 5000")



#discount process

# a = (input("Enter your code: "))
# b = 5000
# c = 500

# match(a == "Z1234"):
#     case 1:
#         print(f"your final price is {b-c}.\nYou got the discount of {c}")
#     case _:
#         print("Your Code is Invalid")





# weather
# a = str(input("Enter your city weather: "))

# match(a):
#     case "sunny":
#         print("Wear sunglass *_* ")
#     case "cold":
#         print("wear Sweter")
#     case "rainy":
#         print("Take Umbrella ")
#     case _:
#         print("choose: sunny, cold, rainy")


# marks cheking

# a = int(input("Enter your Marks in stat :"))
# b = int(input("Enter your marks in Account :"))
# c = int(input("enter your Marks in f'account :"))

# d = (a+b+c)
# e = d* 100/300


# match(e):
#     case e if e<=35:
#         print(f'your marks: {d}\n yout pr: {e} \n your grade"D"')
#     case e if e>=35 and e<=55:
#         print(f'your marks: {d} \nyour pr: {e} \n your grade"C"')
#     case e if e>=55 and e<= 75:
#         print(f'your marks: {d} \nyour pr: {e} \n your grade"B"')
#     case e if e>=75 and e<99:
#         print(f'your marks: {d} \nyour pr: {e} \n your grade "A"')
#     case _:
#         print(f"you're fail")


# a = int(input("Enter your Date :"))
# b = int(input("enter your Month :"))
# c = int(input ("Enter your Year :"))

# match(b):
#     case 1:
#         print(f'{a},january,{c}')
#     case 2 :
#         print(f'{a},February,{c}')
#     case 3:
#         print(f"{a},March,{c}")
#     case 4:
#         print(f"{a},April,{c}")
#     case 5:
#         print(f"{a},May,{c}")
#     case 6:
#         print(f"{a},June,{c}")
#     case 7:
#         print(f"{a},July,{c}")
#     case 8:
#         print(f"{a},Augest,{c}")
#     case 9:
#         print(f"{a},September,{c}")
#     case 10:
#         print(f"{a},octomber,{c}")
#     case 11:
#         print(f"{a},November,{c}")
#     case 12:
#         print(f"{a},December,{c}")
    

#

# print("--- VENDING MACHINE ---")
# print("A: Chips ($1.50) | B: Soda ($2.00) | C: Water ($1.00)")

# choice = input("Select an item (A, B, or C): ").upper()
# money = float(input("Insert money: $"))

# # 1. Match-Case for item selection
# match choice:
#     case "A":
#         price = 1.50
#         item = "Chips"
#     case "B":
#         price = 2.00
#         item = "Soda"
#     case "C":
#         price = 1.00
#         item = "Water"
#     case _:
#         price = 0
#         item = "Unknown"

# # 2. If-Else for payment logic
# if item == "Unknown":
#     print("Invalid selection.")
# elif money >= price:
#     change = money - price
#     print(f"Dispensing {item}. Your change is ${change:.2f}.")
# else:
#     print(f"Insufficient funds. You need ${price - money:.2f} more.")

#


# import random

# print("--- MINI BATTLE SIMULATOR ---")
# print("Moves: 1. Attack | 2. Heal | 3. Run")

# move = input("Choose your move (1-3): ")
# enemy_hp = 50
# player_hp = 50

# # Match-Case for choosing the action
# match move:
#     case "1":
#         damage = random.randint(10, 20)
#         # If-Else for "Critical Hit" logic
#         if damage > 18:
#             print(f"CRITICAL HIT! You dealt {damage} damage.")
#         else:
#             print(f"You hit the enemy for {damage} damage.")
            
#     case "2":
#         heal = 15
#         if player_hp >= 50:
#             print("You are already at full health!")
#         else:
#             player_hp += heal
#             print(f"You healed for {heal} HP.")

#     case "3":
#         # If-Else for chance of success
#         success = random.choice([True, False])
#         if success:
#             print("You escaped successfully!")
#         else:
#             print("You tripped! Escape failed.")

#     case _:
#         print("You stood still and did nothing.")


#

# grade = input("Enter your Letter Grade (A, B, C, D, F): ").upper()
# score = int(input("Enter your actual numeric score (0-100): "))

# match grade:
#     case "A":
#         if score >= 95:
#             print("Excellent! You made the Dean's List.")
#         else:
#             print("Great job on your A!")
#     case "B":
#         if score >= 85:
#             print("Very strong B! Keep pushing.")
#         else:
#             print("Good work.")
#     case "C" | "D": # You can group cases together
#         if score < 65:
#             print("Warning: You are close to failing this bracket.")
#         else:
#             print("You passed, but there is room for improvement.")
#     case "F":
#         print("Failing. Please schedule a meeting with your tutor.")
#     case _:
#         print("That is not a valid grade.")


#

# print("--- SHIPPING CALCULATOR ---")
# print("Zones: 1. Domestic | 2. International | 3. Express")

# zone = input("Enter Zone (1-3): ")
# weight = float(input("Enter package weight in kg: "))

# match zone:
#     case "1":
#         # If-else for weight-based pricing
#         if weight <= 5:
#             cost = 5.00
#         else:
#             cost = 5.00 + (weight - 5) * 0.50
#         print(f"Domestic Shipping Cost: ${cost:.2f}")

#     case "2":
#         if weight <= 2:
#             cost = 15.00
#         else:
#             cost = 15.00 + (weight * 2.00)
#         print(f"International Shipping Cost: ${cost:.2f}")

#     case "3":
#         # Flat fee + heavy package surcharge
#         cost = 25.00
#         if weight > 10:
#             cost += 10.00
#             print("Note: Heavy package surcharge applied.")
#         print(f"Express Shipping Cost: ${cost}")

#     case _:
#         print("Unknown zone. Calculation aborted.")



#punch with numbers


# print("=== Enter your Number to Hit the monster")
# print(f"1. use hand:1-4 : \n2. use sword:5-8 :\n3. use gun:9-10 :")
 
# a = int(input("enter your number :"))
# health = 100
# damage = 10
# match a<=10:
#     case 1:
#         if a<=2:
#             print("you hit 10 points")
#         elif(a<=4):
#             print("you hit 20 points")
#             print(f"you got damage {damage} points \n your health points:{health - damage}")
#         elif(a<=8):
#             print("you hit 30 points")
#             print(f"you got damage {damage + 15} points \n your health points:{health - damage}")
#         elif(a<=10):
#             print("you hit 50 points")
#             print(f"you got damage {damage +20} points \n your health points:{health - damage}")
#         else:
#             print("try  again!!!")
# match b:
#     case 1:
#         if b=="heal":
#             print(b-damage)
