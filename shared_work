"""Coffee Shop Chaos - connected seven-day demo."""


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

            # Set difference finds missing ingredient names.
            missing = required - set(remaining)

            if missing:
                can_serve = False
                break

            # Check ingredient quantities too.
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


# SHARED PART: CONNECT THE GAME

def make_orders(drinks, customer_groups, menu):
    """Build orders for the affordable menu drinks that fit each group best.

    Return the orders and the number of visitors without a matching drink.
    This does not change the shop's inventory or money.
    """
    orders = []
    no_match = 0

    for group in customer_groups:
        best_drink = None
        best_matches = 0

        for drink in menu:
            if drinks[drink]["price"] <= group["budget"]:
                matches = 0

                for preference in group["preferences"]:
                    if preference in drinks[drink]["tags"]:
                        matches += 1

                if matches > best_matches:
                    best_drink = drink
                    best_matches = matches

        if best_drink is None:
            no_match += group["size"]

        else:
            for customer in range(group["size"]):
                orders.append({
                    "order_id": len(orders) + 1,
                    "drink": best_drink,
                    "price": drinks[best_drink]["price"]
                })

    return orders, no_match


def get_choice(question):
    """Ask the question until the player enters 1 or 2."""
    while True:
        choice = input(question).strip()

        if choice == "1" or choice == "2":
            return choice

        print("Please enter 1 or 2.")


def run_game():
    """Connect purchases, menu recommendations, and orders for seven days.

    Money and ingredients carry over. Each run starts a fresh shop.
    The small sample data stays here for this standalone demo.
    Return the final balance and inventory for checking the results.
    """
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
            "ingredients": {"milk": 1, "beans": 1}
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
            "budget": 6.0,
            "size": 2,
            "preferences": ["coffee", "milk"]
        },
        {
            "budget": 4.0,
            "size": 3,
            "preferences": ["cold"]
        }
    ]

    inventory = {
        "milk": 2,
        "beans": 2,
        "tea": 2,
        "water": 2
    }

    ingredient_prices = {
        "milk": 1.0,
        "beans": 1.0,
        "tea": 0.5,
        "water": 0.25
    }

    balance = 30.0
    daily_cost = 4.0
    total_sales = 0.0
    total_expenses = 0.0
    days_completed = 0

    print("COFFEE SHOP CHAOS")
    print("Run the shop for seven days. Money and stock carry over.")
    print(
        f"Starting money: ${balance:.2f}; "
        f"daily operating cost: ${daily_cost:.2f}"
    )

    for day in range(1, 8):
        print(f"\nDAY {day}")
        print(f"Money available: ${balance:.2f}")
        print("Current stock:")

        for ingredient in inventory:
            print(f"  {ingredient}: {inventory[ingredient]}")

        # Forecast demand before the player selects a menu.
        expected_orders, no_match = make_orders(
            drinks, customer_groups, list(drinks)
        )

        predicted_sales = {}

        for drink in drinks:
            predicted_sales[drink] = 0

        for order in expected_orders:
            predicted_sales[order["drink"]] += 1

        print("\n1. RECOMMENDED PURCHASES - ATHENA")

        # Reserve enough money for the daily operating cost.
        spending_budget = max(0, balance - daily_cost)

        recommendation = recommend_purchases(
            inventory,
            recipes,
            predicted_sales,
            ingredient_prices,
            spending_budget
        )

        for ingredient, quantity in recommendation["purchases"].items():
            print(f"  Buy {quantity} {ingredient}")

        if not recommendation["purchases"]:
            print("  No ingredient purchases recommended.")

        print(f"Recommended cost: ${recommendation['total_cost']:.2f}")
        print("Forecast assumes all drinks are offered.")

        spent = 0.0
        choice = get_choice(
            "1 = accept purchases, 2 = skip purchases: "
        )

        if choice == "1":
            # Match the format expected by purchase_pack.
            pack = {
                "cost": recommendation["total_cost"],
                "ingredients": recommendation["purchases"]
            }

            purchased, balance = purchase_pack(
                inventory, balance, pack
            )

            if purchased:
                spent = pack["cost"]
            else:
                print("Not enough money for this purchase.")

        print("\n2. MENU RECOMMENDATION - SHRUTI")

        menu_result = recommend_menu(
            drinks, customer_groups, max_drinks=2
        )
        print(format_menu_summary(menu_result))

        choice = get_choice(
            "1 = use recommended menu, 2 = offer all drinks: "
        )

        if choice == "1":
            menu = menu_result["menu"]
        else:
            menu = list(drinks)

        print("Today's menu:")

        for drink in menu:
            print(f"  {drink}: ${drinks[drink]['price']:.2f}")

        print("\n3. ORDER PROCESSING - ASHLYN")

        orders, no_match = make_orders(
            drinks, customer_groups, menu
        )
        result = process_orders(orders, inventory, recipes)

        print("Orders served:", result["served"])
        print("Orders not served:", result["not_served"])
        print(
            "Visitors without an affordable matching drink:",
            no_match
        )

        expenses = spent + daily_cost
        profit = result["revenue"] - expenses

        # Supply purchases were already deducted by purchase_pack.
        balance = round(
            balance + result["revenue"] - daily_cost, 2
        )

        total_sales += result["revenue"]
        total_expenses += expenses
        days_completed += 1

        print("\n4. DAILY RESULTS")
        print(f"Sales: ${result['revenue']:.2f}")
        print(f"Expenses: ${expenses:.2f}")
        print(f"Daily profit: ${profit:.2f}")
        print(f"Closing balance: ${balance:.2f}")
        print("Ingredients left:")

        for ingredient in inventory:
            print(f"  {ingredient}: {inventory[ingredient]}")

        if balance < 0:
            print("The shop cannot cover its expenses. Game over!")
            break

    profit = round(total_sales - total_expenses, 2)

    print("\nFINAL REPORT")
    print(f"Days completed: {days_completed} of 7")
    print(f"Total sales: ${total_sales:.2f}")
    print(f"Total expenses: ${total_expenses:.2f}")
    print(f"Total profit: ${profit:.2f}")
    print(f"Final balance: ${balance:.2f}")

    if balance < 0:
        print("The shop closed early.")
    elif profit > 0:
        print("Your shop stayed open and made a profit!")
    elif profit == 0:
        print("Your shop stayed open and broke even.")
    else:
        print(
            f"Your shop stayed open but lost ${-profit:.2f} overall."
        )

    return balance, inventory


if __name__ == "__main__":
    run_game()
