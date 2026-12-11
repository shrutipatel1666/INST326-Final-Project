# Coffee Shop Chaos

## Repository Files
- `main.py`: Runs the game from the command line and coordinates each step.
- `menu.py`: Picks the drink menu and formats the menu summary line.
- `orders.py`: Handles player choice prompts and order fulfillment.
- `purchases.py`: Suggests ingredient buys and updates balance/inventory.
- `game_data.json`: Stores sample drinks, recipes, prices, and stock.
- `README.md`: Setup guide, gameplay notes, and sources.

## How to Run
Open a terminal, go into the project folder, and run:
`python3 main.py`

## Gameplay and Output
- Starts by loading game state from `game_data.json`.
- Prints a suggested menu based on customer groups, budgets, and tags.
- Shows recommended ingredient purchases and asks you to buy (`1`) or
  skip (`2`).
- Prints which order IDs were served or missed, plus final revenue,
  cash balance, and remaining inventory.

## Annotated Bibliography
