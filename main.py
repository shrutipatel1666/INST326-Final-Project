"""CLI entry point for Coffee Shop Chaos."""

import json
from menu import format_menu_summary, recommend_menu
from order_processing import process_orders, analyze_daily_performance
from recommend_purchase import purchase_pack, recommend_purchases

DATA_FILE = "data/game_data.json"

def ask_choice(prompt, options):
    """Prompt the user until they enter a valid option key."""
    while True:
        choice = input(prompt).strip()
        if choice in options:
            return choice
        valid = ", ".join(options.keys())
        print(f"Invalid choice. Please enter one of: {valid}")

def load_game_data(path=DATA_FILE):
    """Load game data from a JSON file.

    Primary author: Shruti
    Techniques claimed: none
    """
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def run_cli(data):
    """Run the coffee shop CLI simulation using data from JSON.

    Primary author: Ashlyn
    Techniques claimed: none
    """
    drinks = data["drinks"]
    recipes = data["recipes"]
    groups = data["customer_groups"]
    inventory = dict(data["inventory"])
    prices = data["prices"]
    balance = float(data["balance"])
    requests = data["sample_requests"]

    print("COFFEE SHOP CHAOS")
    print(f"Starting balance: ${balance:.2f}")
    print("Starting inventory:", inventory)

    menu_res = recommend_menu(drinks, groups, max_drinks=2)
    print("\nMENU RECOMMENDATION")
    print(format_menu_summary(menu_res))

    orders = []
    predicted_sales = {drink: 0 for drink in menu_res["menu"]}
    for drink in requests:
        if drink in menu_res["menu"]:
            orders.append({
                "order_id": len(orders) + 1,
                "drink": drink,
                "price": drinks[drink]["price"],
            })
            predicted_sales[drink] += 1

    rec = recommend_purchases(
        inventory, recipes, predicted_sales, prices, balance
    )
    print("\nRECOMMENDED PURCHASES")
    for ing, qty in rec["purchases"].items():
        print(f"Buy {qty} {ing}")
    print(f"Purchase cost: ${rec['total_cost']:.2f}")

    buy_options = {"1": "Yes", "2": "No"}
    print("1. Buy recommended pack")
    print("2. Skip purchase")
    choice = ask_choice("Choose option: ", buy_options)

    if choice == "1":
        pack = {"cost": rec["total_cost"], "ingredients": rec["purchases"]}
        bought, balance = purchase_pack(inventory, balance, pack)
        if bought:
            print(f"Purchased! Balance: ${balance:.2f}")
        else:
            print("Not enough money for pack.")
    else:
        print("Skipped purchase.")

    outcome = process_orders(orders, inventory, recipes)
    
    # Add sales revenue to the balance after purchases.
    balance = round(balance + outcome["revenue"], 2)

    print("\nORDER RESULTS")
    print("Served orders:", outcome["served"])
    print("Unserved orders:", outcome["not_served"])
    print(f"Revenue: ${outcome['revenue']:.2f}")
    print(f"Ending balance: ${balance:.2f}")
    print("Ending inventory:", inventory)

    # Use your second function to analyze the results.
    performance = analyze_daily_performance(orders, outcome)

    print("\nDAILY PERFORMANCE")
    print(performance["report"])


if __name__ == "__main__":
    game_data = load_game_data()
    run_cli(game_data)
