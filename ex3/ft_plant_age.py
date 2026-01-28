print("Enter plant age: ", end="")
str_plant_age = input()
plant_age = float(str_plant_age)

if plant_age >= 60:
    print("Plant is ready to harvest!")
elif  plant_age < 60:
    print("Plant needs more time to grow.")