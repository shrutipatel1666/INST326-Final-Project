"""Coffee Shop Chaos - order processing function"""


def process_orders(orders, inventory, recipes):
    """Choose which orders to serve using available ingredients.

    Serve the most customers possible. Break ties by revenue,
    then by earlier positions in the player's order list.

    Use set difference to check for missing ingredient names.
    Use f-strings to show helpful error messages.

    Update inventory only after choosing the best plan.
    Return the orders served, orders not served, and revenue.
    """
    for ingredient, quantity in inventory.items():
        if quantity < 0:
            raise ValueError(
                f"The amount of {ingredient} cannot be negative."
            )

    for drink, recipe in recipes.items():
        for ingredient, quantity in recipe["ingredients"].items():
            if quantity < 0:
                raise ValueError(
                    f"The amount of {ingredient} in {drink} "
                    f"cannot be negative."
                )

    for order in orders:
        drink = order["drink"]
        if drink not in recipes:
            raise KeyError(f"No recipe was found for {drink}.")

    # Each order can be included or skipped.
    all_plans = [[]]
    for position in range(len(orders)):
        new_plans = []
        for plan in all_plans:
            new_plans.append(plan + [position])
        all_plans.extend(new_plans)

    best_plan = []
    best_revenue = 0.0

    for plan in all_plans:
        remaining = {}
        for ingredient in inventory:
            remaining[ingredient] = inventory[ingredient]

        revenue = 0.0
        can_serve = True

        for position in plan:
            order = orders[position]
            ingredients = recipes[order["drink"]]["ingredients"]

            required = set()
            for ingredient, quantity in ingredients.items():
                if quantity > 0:
                    required.add(ingredient)

            # Set difference finds required names missing from stock.
            missing = required - set(remaining)

            if missing:
                can_serve = False
                break

            # Existing ingredients must also have enough units.
            for ingredient in required:
                if remaining[ingredient] < ingredients[ingredient]:
                    can_serve = False
                    break

            if not can_serve:
                break

            for ingredient in required:
                remaining[ingredient] -= ingredients[ingredient]

            revenue += order["price"]

        if not can_serve:
            continue

        revenue = round(revenue, 2)
        is_better = False

        if len(plan) > len(best_plan):
            is_better = True
        elif len(plan) == len(best_plan):
            if revenue > best_revenue:
                is_better = True
            elif revenue == best_revenue:
                if plan < best_plan:
                    is_better = True

        if is_better:
            best_plan = plan
            best_revenue = revenue

    served = []
    not_served = []

    for position in range(len(orders)):
        order = orders[position]

        if position in best_plan:
            served.append(order["order_id"])
            ingredients = recipes[order["drink"]]["ingredients"]

            for ingredient, quantity in ingredients.items():
                if quantity > 0:
                    inventory[ingredient] -= quantity
        else:
            not_served.append(order["order_id"])

    return {
        "served": served,
        "not_served": not_served,
        "revenue": best_revenue
    }
