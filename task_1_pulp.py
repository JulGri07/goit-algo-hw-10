from pulp import LpMaximize, LpProblem, LpVariable, lpSum, LpStatus


def solve_production():
    # Model
    model = LpProblem("Drink_Production_Optimization", LpMaximize)

    # Decision variables (how many units to produce)
    lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
    juice = LpVariable("FruitJuice", lowBound=0, cat="Integer")

    # Objective: maximize total produced drinks
    model += lemonade + juice, "Total_Products"

    # Constraints (resources)
    # Water: 2 per lemonade, 1 per juice
    model += 2 * lemonade + 1 * juice <= 100, "Water"

    # Sugar: 1 per lemonade
    model += 1 * lemonade <= 50, "Sugar"

    # Lemon juice: 1 per lemonade
    model += 1 * lemonade <= 30, "Lemon_Juice"

    # Fruit puree: 2 per juice
    model += 2 * juice <= 40, "Fruit_Puree"

    # Solve
    model.solve()

    return {
        "status": LpStatus[model.status],
        "lemonade": int(lemonade.value()),
        "fruit_juice": int(juice.value()),
        "total": int((lemonade + juice).value()),
    }


if __name__ == "__main__":
    result = solve_production()
    print("Status:", result["status"])
    print("Lemonade:", result["lemonade"])
    print("Fruit juice:", result["fruit_juice"])
    print("Total:", result["total"])