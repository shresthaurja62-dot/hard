print("------Daily Expenditure-------")
print("""Necessities : 
        1. Grocery
        2. Make-up
        3. Food
        4. Gas
        5. Out-door activitives
        6. Exit """)
sum=0
import json 
import os
from datetime import date
if os.path.exists("exp.json"):
    with open("exp.json","r") as file:
        dict=json.load(file)
else:
 dict={
    "Date":str(date.today()),
    "Grocery":[],
    "Make-up":[],
    "Food":[],
    "Gas":[],
    "Out-Door":[],
}
today=str(date.today())
if dict["Date"] != today:
 dict={
    "Date":today,
    "Grocery":[],
    "Make-up":[],
    "Food":[],
    "Gas":[],
    "Out-Door":[],
 }
while True:
    x=int(input("Enter your expenditure : "))
    match(x):
        case 1:
            exp=float(input("Enter expenditure :"))
            sum=sum+exp
            dict["Grocery"].append(exp)
        case 2:
            exp=float(input("Enter expenditure :"))
            sum=sum+exp
            dict["Make-up"].append(exp)
        case 3:
            exp=float(input("Enter expenditure :"))
            sum=sum+exp
            dict["Food"].append(exp)
        case 4:
            exp=float(input("Enter expenditure :"))
            sum=sum+exp
            dict["Gas"].append(exp)
        case 5:
            exp=float(input("Enter expenditure :"))
            sum=sum+exp
            dict["Out-Door"].append(exp)
        case 6:
            break
        case _:
            print(404)
with open("exp.json","w") as file:
    json.dump(dict,file,indent=4)
print(f"Total is {sum}")
for name , cost in dict.items():
    print(f"{name} : {cost}")
avg=sum/len(dict.items())
print(f"Your avg is {avg}")
