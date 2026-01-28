print("Days since last watering: ", end="")
str_water_time = input()
water_time = float(str_water_time)

if water_time >= 2:
    print("Water the plants!")
elif  water_time < 2:
    print("Plants are fine")