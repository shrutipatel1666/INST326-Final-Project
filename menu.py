"""Menu recommendation logic for Coffee Shop Chaos."""


def recommend_menu(drinks, customer_groups, max_drinks=3):
    """Pick the best drink menu for customer groups without prep timers.

    Primary author: Shruti Patel
    Techniques demonstrated: optional parameters

    Args:
        drinks (dict): Maps drink names to a dict with 'price' (float)
            and 'tags' (list of str).
        customer_groups (list): List of dicts with 'budget' (float),
            'size' (int), and 'preferences' (list of str).
        max_drinks (int, optional): Max drinks allowed on the menu.
            Defaults to 3.

    Returns:
        dict: Best menu details with keys 'menu' (list of str), 'score'
            (int), and 'unserved_groups' (list of int indices).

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
        return {"menu": [], "score": 0, "unserved_groups": unserved}

    # Build all valid menu combinations up to max_drinks (1, 2, or 3 drinks)
    all_menus = [[]]
    limit = min(max_drinks, len(drink_names))

    for i in range(len(drink_names)):
        if limit >= 1:
            all_menus.append([drink_names[i]])
        for j in range(i + 1, len(drink_names)):
            if limit >= 2:
                all_menus.append(sorted([drink_names[i], drink_names[j]]))
            for k in range(j + 1, len(drink_names)):
                if limit >= 3:
                    all_menus.append(
                        sorted([drink_names[i], drink_names[j], drink_names[k]])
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

        # Pick higher score; break ties by fewer drinks, then alphabetically
        if (menu_score > best_score or
                (menu_score == best_score and len(menu) < len(best_menu)) or
                (menu_score == best_score and len(menu) == len(best_menu) and
                 menu < best_menu)):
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

    Primary author: Shruti Patel
    Techniques demonstrated: conditional expressions

    Args:
        result (dict): Dictionary returned by recommend_menu.

    Returns:
        str: Summary of the recommended menu and match score.
    """
    drinks_text = ", ".join(result["menu"]) if result["menu"] else "None"
    return (
        f"Recommended menu: {drinks_text} | "
        f"Score: {result['score']} | "
        f"Unserved groups: {len(result['unserved_groups'])}"
    )


if __name__ == "__main__":
    sample_drinks = {
        "Latte": {"price": 5.0, "tags": ["hot", "coffee", "milk"]},
        "Iced Tea": {"price": 3.0, "tags": ["cold", "tea"]},
        "Espresso": {"price": 3.5, "tags": ["hot", "coffee"]},
    }
    sample_groups = [
        {"budget": 6.0, "size": 2, "preferences": ["coffee", "milk"]},
        {"budget": 4.0, "size": 3, "preferences": ["cold"]},
    ]
    demo = recommend_menu(sample_drinks, sample_groups, max_drinks=2)
    print(format_menu_summary(demo))