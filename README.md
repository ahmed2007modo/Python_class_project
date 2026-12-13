# Football Club Intelligence

A Python console application for viewing football players, clubs, match results and transfer records. The project demonstrates object-oriented programming, validation, CSV file handling, exception handling, modules, loops, conditions and user input.

## Features

- Load player, club, match and transfer records from CSV files.
- Represent records using four classes: `Players`, `Club`, `Match` and `Transfer`.
- Validate the data when objects are created.
- Display each record category through an interactive menu.
- Calculate player overall rating, estimated market value, goal ratio and goal contributions.
- Calculate contract duration and remaining contract days.
- Save updated object lists back to CSV using the functions in `file_handler.py`.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Starts the application and displays the menu. |
| `Player.py` | Player class and player validation. |
| `Club.py` | Club class, player list and club statistics. |
| `Match.py` | Match class and match validation. |
| `Transfer.py` | Transfer class, contract dates and status validation. |
| `file_handler.py` | CSV loading and saving functions. |
| `players.csv` | Player records. |
| `clubs.csv` | Club records. |
| `matches.csv` | Match records. |
| `transfers.csv` | Transfer records. |

## Requirements

- Python 3.9 or later.
- No third-party Python packages are required.

## Run the application

1. Download or clone this repository.
2. Keep the Python files and CSV files in the same project folder.
3. Open a terminal in that folder.
4. Run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## Menu

- `1`: Show all players.
- `2`: Show all clubs.
- `3`: Show all matches.
- `4`: Show all transfers.
- `5`: Show the number of records in each category.
- `0`: Exit.

## Class relationship overview

- A `Club` contains a list of `Players` objects.
- A `Match` stores the home club, away club, date, score and competition.
- A `Transfer` stores the player name, selling club, buying club, fee, contract dates and status.
- `file_handler.py` converts CSV rows into objects and writes objects back to CSV.

## Data validation

The classes check that required text fields are not empty, numeric fields have valid types and ranges, dates are real calendar dates, IDs follow the project's format, and transfer status is one of `accepted`, `rejected` or `pending`.

The dataset includes historical/simulated records and may contain clubs or players that are not present in the separate clubs or players CSV file. For that reason, match and transfer records validate that names are provided rather than requiring every referenced name to exist in another CSV file.
