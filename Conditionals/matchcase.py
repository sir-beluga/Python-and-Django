day=int(input("Enter a numner (1-7): "))
match day:
    case 1:
        print("sunday")
    case 2:
        print('Monday')
    case 3:
        print('Tuesday')
    case 4:
        print('wednesday')
    case 5:
        print('Thursday')
    case 6:
        print('Friday')
    case 7:
        print('Saturday')
    case _:
        print("No days found")



day=int(input("Enter day: "))
match day:
    case 1|2|3|4|5:
        print("It's weekday")
    case 6|7:
        print('I love weekends')
    case _:
        print("no day found")