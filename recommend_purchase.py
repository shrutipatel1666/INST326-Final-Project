def recommend_purchases(inventory, recipes, predicted_sales, prices, budget):
    """
    This function helps us figure out what ingredients we
    need to buy based on what we already have and how many
    drinks we expect to sell.

    It returns the recommended purchases, the total cost,
    and how many drinks we can make without going over budget.

    Primary author: Athena Djan
    Technique: Dictionary comprehension
    """
    available = inventory.copy()
    purchases = {}
    total_cost = 0

    supported_sales = {drink: 0 for drink in predicted_sales}

    for drink in predicted_sales:
        recipe = recipes[drink]["ingredients"]

        for order in range(predicted_sales[drink]):
            needed = {}
            cost = 0

            # Check what ingredients we need to buy
            for ingredient in recipe:
                amount = recipe[ingredient]
                current = available.get(ingredient, 0)

                if current < amount:
                    missing = amount - current
                    needed[ingredient] = missing
                    cost += missing * prices[ingredient]

            # Make sure we have enough money
            if total_cost + cost <= budget:

                for ingredient in needed:
                    quantity = needed[ingredient]

                    purchases[ingredient] = purchases.get(ingredient, 0) + quantity
                    available[ingredient] = available.get(ingredient, 0) + quantity

                total_cost += cost

                # Remove ingredients used for the drink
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

    Primary author: Athena Djan
    Technique: Sequence unpacking
    """
    if pack["cost"] > balance:
        return False, balance

    for ingredient, quantity in pack["ingredients"].items():
        inventory[ingredient] = inventory.get(ingredient, 0) + quantity

    balance -= pack["cost"]

    return True, round(balance, 2)
