def ft_print_days(days, day):
    print("Day ", day)
    day += 1
    if day < days:
        ft_print_days(days, day)
    else:
        print("Harvest time!")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    ft_print_days(days, 1)


ft_count_harvest_recursive()
