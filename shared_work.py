"""Coffee Shop Chaos - three parts in one small demo."""


# SHRUTI'S PART: MENU RECOMMENDATION

def recommend_menu(drinks, customer_groups, max_drinks=3):
    """Pick the best drink menu for customer groups without prep timers.

    Techniques: optional parameters

    Args:
        drinks: Maps drink names to a dict with 'price' and 'tags'.
        customer_groups: List of dicts with 'budget', 'size', and
            'preferences'.
        max_drinks: Max drinks allowed on the menu. Defaults to 3.

    Returns:
        Best menu details with keys 'menu', 'score', and 'unserved_groups'.

    Raises:
        ValueError: If max_drinks, price, budget, or size is negative.
    """
    if max_drinks < 0:
        raise ValueError("max_drinks cannot be negative.")

    for drink_name in drinks:
        if drinks[drink_name]["price"] < 0:
            raise ValueError("Price cannot be negative.")

    for group in customer_groups:
        if group["budget"] < 0 or group["size"] < 0:
            raise ValueError("Budget and size cannot be negative.")

    drink_names = list(drinks.keys())

    if max_drinks == 0 or len(drink_names) == 0:
        unserved = []
        for i in range(len(customer_groups)):
            unserved.append(i)

        return {
            "menu": [],
            "score": 0,
            "unserved_groups": unserved
        }

    # Check menus containing up to three drinks.
    all_menus = [[]]
    limit = min(max_drinks, len(drink_names))

    for i in range(len(drink_names)):
        if limit >= 1:
            all_menus.append([drink_names[i]])

        for j in range(i + 1, len(drink_names)):
            if limit >= 2:
                all_menus.append(
                    sorted([drink_names[i], drink_names[j]])
                )

            for k in range(j + 1, len(drink_names)):
                if limit >= 3:
                    all_menus.append(
                        sorted([
                            drink_names[i],
                            drink_names[j],
                            drink_names[k]
                        ])
                    )

    best_menu = []
    best_score = -1
    best_unserved = []

    for menu in all_menus:
        menu_score = 0
        unserved = []

        for g_index in range(len(customer_groups)):
            group = customer_groups[g_index]
            top_matches = -1

            for d_name in menu:
                d_info = drinks[d_name]

                if d_info["price"] <= group["budget"]:
                    matches = 0

                    for tag in group["preferences"]:
                        if tag in d_info["tags"]:
                            matches += 1

                    if matches > top_matches:
                        top_matches = matches

            if top_matches > 0:
                menu_score += top_matches * group["size"]
            else:
                unserved.append(g_index)

        # Break ties by fewer drinks, then alphabetical order.
        if (
            menu_score > best_score
            or (
                menu_score == best_score
                and len(menu) < len(best_menu)
            )
            or (
                menu_score == best_score
                and len(menu) == len(best_menu)
                and menu < best_menu
            )
        ):
            best_score = menu_score
            best_menu = menu
            best_unserved = unserved

    if best_score == -1:
        best_score = 0

    return {
        "menu": best_menu,
        "score": best_score,
        "unserved_groups": best_unserved
    }


def format_menu_summary(result):
    """Turn a menu recommendation result into a short readable message.

    Techniques: conditional expressions

    Args:
        result: Dictionary returned by recommend_menu.

    Returns:
        Summary of the recommended menu and match score.
    """
    drinks_text = ", ".join(result["menu"]) if result["menu"] else "None"

    return (
        f"Recommended menu: {drinks_text} | "
        f"Score: {result['score']} | "
        f"Unserved groups: {len(result['unserved_groups'])}"
    )


# ASHLYN'S PART: ORDER PROCESSING

"""Choose customer orders and summarize the results."""


def process_orders(orders, inventory, recipes):
    """Choose which orders to serve using available ingredients.

    Primary author: Ashlyn Chandra.
    Technique claimed: set operations (difference).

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

    Primary author: Ashlyn Chandra.
    Technique claimed: f-strings containing expressions.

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


# ATHENA'S PART: INGREDIENT PURCHASES

def recommend_purchases(inventory, recipes, predicted_sales, prices, budget):
    """
    This function helps us figure out what ingredients we
    need to buy based on what we already have and how many
    drinks we expect to sell.

    It returns the recommended purchases, the total cost,
    and how many drinks we can make without going over budget.

    Technique: Dictionary comprehension
    """
    available = {}

    for ingredient in inventory:
        available[ingredient] = inventory[ingredient]

    purchases = {}
    total_cost = 0

    supported_sales = {drink: 0 for drink in predicted_sales}

    for drink in predicted_sales:
        recipe = recipes[drink]["ingredients"]

        for order in range(predicted_sales[drink]):
            needed = {}
            cost = 0

            # Check what ingredients we need to buy.
            for ingredient in recipe:
                amount = recipe[ingredient]
                current = available.get(ingredient, 0)

                if current < amount:
                    missing = amount - current
                    needed[ingredient] = missing
                    cost += missing * prices[ingredient]

            # Make sure we have enough money.
            if total_cost + cost <= budget:
                for ingredient in needed:
                    quantity = needed[ingredient]

                    purchases[ingredient] = (
                        purchases.get(ingredient, 0) + quantity
                    )
                    available[ingredient] = (
                        available.get(ingredient, 0) + quantity
                    )

                total_cost += cost

                # Remove ingredients used for the drink.
                for ingredient in recipe:
                    available[ingredient] -= recipe[ingredient]

                supported_sales[drink] += 1

    return {
        "purchases": purchases,
        "total_cost": round(total_cost, 2),
        "supported_sales": supported_sales
    }


def purchase_pack(inventory, balance, pack):
    """
    This function allows us to purchase more ingredients
    for the coffee shop if we have enough money.

    If we cannot afford the pack, our inventory and balance
    stay the same. Otherwise, we add the ingredients to our
    inventory and subtract the cost from our balance.

    Technique: Sequence unpacking
    """
    if pack["cost"] > balance:
        return False, balance

    for ingredient, quantity in pack["ingredients"].items():
        inventory[ingredient] = inventory.get(ingredient, 0) + quantity

    balance -= pack["cost"]

    return True, round(balance, 2)


# SMALL DEMO: RUN ALL THREE PARTS TOGETHER

if __name__ == "__main__":
    drinks = {
        "Latte": {
            "price": 5.0,
            "tags": ["hot", "coffee", "milk"]
        },
        "Iced Tea": {
            "price": 3.0,
            "tags": ["cold", "tea"]
        },
        "Espresso": {
            "price": 3.5,
            "tags": ["hot", "coffee"]
        }
    }

    recipes = {
        "Latte": {
            "ingredients": {"beans": 1, "milk": 1}
        },
        "Iced Tea": {
            "ingredients": {"tea": 1, "water": 1}
        },
        "Espresso": {
            "ingredients": {"beans": 1}
        }
    }

    customer_groups = [
        {
            "budget": 6,
            "size": 2,
            "preferences": ["coffee", "milk"]
        },
        {
            "budget": 4,
            "size": 3,
            "preferences": ["cold"]
        }
    ]

    inventory = {
        "beans": 0,
        "milk": 1,
        "tea": 0,
        "water": 0
    }

    prices = {
        "beans": 1.0,
        "milk": 1.0,
        "tea": 0.5,
        "water": 0.25
    }

    balance = 10.0

    print("COFFEE SHOP CHAOS - SMALL DEMO")
    print(f"Starting balance: ${balance:.2f}")
    print("Starting ingredients:", inventory)

    # SHRUTI: recommend the menu.
    print("\nSHRUTI - MENU RECOMMENDATION")

    menu_result = recommend_menu(
        drinks, customer_groups, max_drinks=2
    )
    print(format_menu_summary(menu_result))

    # These customers want two lattes and three iced teas.
    sample_requests = [
        "Latte",
        "Latte",
        "Iced Tea",
        "Iced Tea",
        "Iced Tea"
    ]

    orders = []
    predicted_sales = {}

    for drink in menu_result["menu"]:
        predicted_sales[drink] = 0

    for drink in sample_requests:
        if drink in menu_result["menu"]:
            orders.append({
                "order_id": len(orders) + 1,
                "drink": drink,
                "price": drinks[drink]["price"]
            })
            predicted_sales[drink] += 1

    # ATHENA: recommend and buy the ingredients.
    print("\nATHENA - RECOMMENDED PURCHASES")

    recommendation = recommend_purchases(
        inventory,
        recipes,
        predicted_sales,
        prices,
        balance
    )

    for ingredient, quantity in recommendation["purchases"].items():
        print(f"Buy {quantity} {ingredient}")

    print(f"Purchase cost: ${recommendation['total_cost']:.2f}")

    pack = {
        "cost": recommendation["total_cost"],
        "ingredients": recommendation["purchases"]
    }

    purchased, balance = purchase_pack(inventory, balance, pack)

    if purchased:
        print(f"Balance after buying: ${balance:.2f}")
    else:
        print("Not enough money. No ingredients were purchased.")

    # ASHLYN: process orders using the purchased ingredients.
    print("\nASHLYN - ORDER PROCESSING")

    result = process_orders(orders, inventory, recipes)
    balance = round(balance + result["revenue"], 2)

    print("Orders served:", result["served"])
    print("Orders not served:", result["not_served"])
    print(f"Sales earned: ${result['revenue']:.2f}")
    print(f"Final balance: ${balance:.2f}")
    print("Ingredients left:", inventory)
