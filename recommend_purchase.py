def recommend_purchases(inventory, recipes, predicted_sales, prices, budget):
    """
    Recommend ingredients to buy based on expected sales,
    current inventory, and available budget.
    """
    available = inventory.copy()
    purchases = {}
    supported_sales = {}
    total_cost = 0

    for drink in predicted_sales:
        supported_sales[drink] = 0
        recipe = recipes[drink]["ingredients"]

        for order in range(predicted_sales[drink]):
            needed = {}
            cost = 0

            # Check which ingredients are missing
            for ingredient in recipe:
                amount = recipe[ingredient]
                current = available.get(ingredient, 0)

                if current < amount:
                    missing = amount - current
                    needed[ingredient] = missing
                    cost += missing * prices[ingredient]

            # Check if we can afford the ingredients
            if total_cost + cost <= budget:
                for ingredient in needed:
                    quantity = needed[ingredient]

                    purchases[ingredient] = purchases.get(ingredient, 0) + quantity
                    available[ingredient] = available.get(ingredient, 0) + quantity

                total_cost += cost

                # Use ingredients to make the drink
                for ingredient in recipe:
                    available[ingredient] -= recipe[ingredient]

                supported_sales[drink] += 1

    return {
        "purchases": purchases,
        "total_cost": round(total_cost, 2),
        "supported_sales": supported_sales
    }
