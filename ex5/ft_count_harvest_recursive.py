print("Days until harvest:", end="")
str_days_until_harvest = input()
days_until_harvest = int(str_days_until_harvest)

def count_days(day,  days_until_harvest):
        if day > days_until_harvest:
            return
        print(f"Day {day}")
        count_days(day +1, days_until_harvest)

count_days(1, days_until_harvest)