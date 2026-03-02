def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    print(seed_type + " seeds: ", end="")
    if (unit == "packets"):
        print(quantity, end=" ")
        print("packets available")
    elif (unit == "grams"):
        print(quantity, end=" ")
        print("grams total")
    elif (unit == "area"):
        print("covers ", end="")
        print(quantity, end=" ")
        print("square meters")
    else:
        print("Unknown unit type")
