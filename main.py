name=input("enter your name:")
age=int(input("enter your age:"))
weight=float(input("enter your weight (kg)"))
height=float(input("enter your height(meter):"))
worked_hours=float(input("enter your working hours:"))
hourly_salary=float(input("enter your hourly salary:"))
#age calculation
current_year=2026
birht_year=current_year-age
#bmi calculation
bmi=weight/(height*height)
#total salary calculation
total_salary=hourly_salary*worked_hours
print("Name:",name)
print("Age:",age)
print("Birht year:",birht_year)
print("BMI:",bmi)
print("Total salary:",total_salary )
