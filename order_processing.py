"""Choose customer orders and summarize the results."""


def process_orders(orders, inventory, recipes):
    """Choose which orders to serve using available ingredients.

    Technique: set operations (difference).

    Serve the most customers possible. Break ties by revenue, then by
    earlier positions in the order list.

    Check every order combination. Use set difference to detect missing
    ingredient names. Update inventory only after choosing the best plan.

    Return served order IDs, unserved order IDs, and revenue.

    Orders must have unique IDs and nonnegative prices with at most two
    decimal places. Ingredient quantities must be nonnegative integers.
    This search is intended for small order lists.
    """
    for ingredient, quantity in inventory.items():
        if quantity < 0:
            raise ValueError(
                "The amount of " + ingredient + " cannot be negative."
            )

    for drink, recipe in recipes.items():
        for ingredient, quantity in recipe["ingredients"].items():
            if quantity < 0:
                raise ValueError(
                    "The amount of " + ingredient + " in " + drink
                    + " cannot be negative."
                )

    for order in orders:
        if order["drink"] not in recipes:
            raise KeyError(
                "No recipe was found for " + order["drink"] + "."
            )

    # Build every combination by including or skipping each order.
    all_plans = [[]]

    for position in range(len(orders)):
        new_plans = []

        for plan in all_plans:
            new_plans.append(plan + [position])

        all_plans.extend(new_plans)

    best_plan = []
    best_revenue = 0

    for plan in all_plans:
        remaining = dict(inventory)
        revenue = 0
        can_serve = True

        for position in plan:
            order = orders[position]
            ingredients = recipes[order["drink"]]["ingredients"]

            required = set()

            for ingredient, quantity in ingredients.items():
                if quantity > 0:
                    required.add(ingredient)

            # Set difference finds ingredient names missing from inventory.
            missing = required - set(remaining)

            if missing:
                can_serve = False
                break

            for ingredient in required:
                if remaining[ingredient] < ingredients[ingredient]:
                    can_serve = False
                    break

            if not can_serve:
                break

            for ingredient in required:
                remaining[ingredient] -= ingredients[ingredient]

            # Compare revenue using cents to avoid floating-point ties.
            revenue += round(order["price"] * 100)

        if not can_serve:
            continue

        is_better = False

        if len(plan) > len(best_plan):
            is_better = True

        elif len(plan) == len(best_plan):
            if revenue > best_revenue:
                is_better = True

            elif revenue == best_revenue and plan < best_plan:
                is_better = True

        if is_better:
            best_plan = plan
            best_revenue = revenue

    served = []
    not_served = []

    # Only change the actual inventory after choosing the best plan.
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
        "revenue": best_revenue / 100
    }


def analyze_daily_performance(orders, outcome):
    """Calculate fulfillment, revenue by drink, and missed demand.

    Technique: f-strings containing expressions.

    Use the original orders and the result from process_orders.
    Group the results by drink, calculate the fulfillment rate and average
    sale, and identify all drinks tied for the most missed orders.

    Return the calculated metrics and a formatted report without changing
    the inputs. When there are no orders, return a zero fulfillment rate
    and show N/A in the report.
    """
    details = {}
    served_count = 0

    for order in orders:
        drink = order["drink"]

        if drink not in details:
            details[drink] = {
                "requested": 0,
                "served": 0,
                "missed": 0,
                "revenue": 0.0
            }

        details[drink]["requested"] += 1

        if order["order_id"] in outcome["served"]:
            details[drink]["served"] += 1
            details[drink]["revenue"] += order["price"]
            served_count += 1
        else:
            details[drink]["missed"] += 1

    report = []
    largest_shortage = 0
    shortage_drinks = []

    for drink in details:
        summary = details[drink]
        summary["revenue"] = round(summary["revenue"], 2)
        missed = summary["missed"]

        if missed > largest_shortage:
            largest_shortage = missed
            shortage_drinks = [drink]

        elif missed > 0 and missed == largest_shortage:
            shortage_drinks.append(drink)

        report.append(
            f"{drink}: {summary['served']}/{summary['requested']} served "
            f"({100 * summary['served'] / summary['requested']:.1f}%); "
            f"missed {summary['requested'] - summary['served']}; "
            f"sales ${summary['revenue']:.2f}"
        )

    fulfillment = 0.0

    if orders:
        fulfillment = served_count / len(orders)
        report.append(
            f"Overall fulfillment: {100 * served_count / len(orders):.1f}%"
        )
    else:
        report.append("Overall fulfillment: N/A (no orders)")

    average_sale = 0.0

    if served_count > 0:
        average_sale = outcome["revenue"] / served_count
        report.append(
            f"Average sale: ${outcome['revenue'] / served_count:.2f}"
        )
    else:
        report.append("Average sale: N/A (no orders served)")

    if shortage_drinks:
        report.append(
            "Most missed orders: " + ", ".join(shortage_drinks)
        )
    else:
        report.append("All orders were served.")

    return {
        "requested": len(orders),
        "served": served_count,
        "missed": len(orders) - served_count,
        "fulfillment_rate": fulfillment,
        "average_sale": round(average_sale, 2),
        "by_drink": details,
        "largest_shortage_drinks": shortage_drinks,
        "report": "\n".join(report)
    }
