temperature = input("Введите температуру (целое число): ")
is_rainy = input("Введите \"yes\" - если есть осадки, введите \"no\" - если нет: ")
is_raining_heavily = input("Введите \"yes\" - если осадки сильные, введите \"no\" - если осадки не сильные: ")


if 20 < int(temperature) < 30:
    if is_rainy.lower() == "yes":
        print("Футболка, шорты и дождевик")
    else:
        print("Футболка и шорты")
elif 0 < int(temperature) <= 20:
    if is_rainy.lower() == "no":
        print("Пальто")
    else:
        if is_raining_heavily.lower():
            print("Пальто и резиновые сапоги")
        else:
            print("Пальто и дождевик")
elif int(temperature) < 0:
    print("Пуховик")
else:
    print("Одежда по ситуации")