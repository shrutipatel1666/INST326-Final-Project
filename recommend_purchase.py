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

