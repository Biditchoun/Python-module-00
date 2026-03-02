def recursive_part(i):
    if (i > 1):
        recursive_part(i - 1)
    print("Day ", end="")
    print(i)


def ft_count_harvest_recursive():
    lim = int(input("Days until harvest: "))
    recursive_part(lim)
    print("Harvest time!")
