import pulp

def main():
    model = pulp.LpProblem("Drink_Production_Optimization", pulp.LpMaximize)

    lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
    juice = pulp.LpVariable("FruitJuice", lowBound=0, cat="Integer")

    model += lemonade + juice, "Total_Products"

    water = 100
    sugar = 50
    lemon_juice = 30
    fruit_puree = 40

    model += 2 * lemonade + 1 * juice <= water, "Water_Constraint"

    model += 1 * lemonade <= sugar, "Sugar_Constraint"

    model += 1 * lemonade <= lemon_juice, "LemonJuice_Constraint"

    model += 2 * juice <= fruit_puree, "FruitPuree_Constraint"

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    status = pulp.LpStatus[model.status]
    print("Status:", status)

    if status != "Optimal":
        print("No optimal solution found.")
        return

    lemonade_val = int(pulp.value(lemonade))
    juice_val = int(pulp.value(juice))
    total = lemonade_val + juice_val

    print("Lemonade:", lemonade_val)
    print("Fruit juice:", juice_val)
    print("Total products:", total)

    used_water = 2 * lemonade_val + 1 * juice_val
    used_sugar = lemonade_val
    used_lemon = lemonade_val
    used_puree = 2 * juice_val

    print("\nResources used:")
    print(f"Water: {used_water}/{water}")
    print(f"Sugar: {used_sugar}/{sugar}")
    print(f"Lemon juice: {used_lemon}/{lemon_juice}")
    print(f"Fruit puree: {used_puree}/{fruit_puree}")

if __name__ == "__main__":
    main()
