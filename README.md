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

## Attribution

| Method/function | Primary author | Techniques demonstrated |
| --- | --- | --- |
| recommend_purchases | Athena Djan | Comprehensions or generator expressions |
| purchase_pack | Athena Djan | Sequence unpacking |
| recommend_menu | Shruti Patel | Optional parameters and/or keyword arguments |
| format_menu_summary | Shruti Patel | Conditional expressions |
| process_orders | Ashlyn Chandra | Set operations|
| analyze_daily_performance | Ashlyn Chandra | f-strings containing expressions 

The functions `run_cli` and `load_game_data` were shared contributions by Team Beryllium and are not being claimed for individual credit.
