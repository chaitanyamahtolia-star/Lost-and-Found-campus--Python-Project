# Lost-and-Found-campus--Python-Project
This is my first Python complete Project
# Smart Campus Lost & Found

A simple Python-based command-line application designed to help manage lost and found items on a campus.

The system allows users to report lost or found items, search for items, find possible matches, and update an item's status when it is claimed. Item information is stored in a CSV file so it can be loaded again when the program is restarted.

## Features

- Report lost items with details such as name, category, location, and contact.
- Report found items in the same way.
- View all registered lost and found items.
- Search for open items by category.
- Automatically compare lost and found items to find possible matches.
- Claim an item and change its status from **Open** to **Claimed**.
- Save and load item data using a CSV file.

## Match System

The match checker uses a simple scoring system:

- **Same category:** 50 points
- **Same location:** 30 points
- **Matching keyword:** 20 points

A score of **50 or more** is treated as a possible match.

## Built With

- Python
- CSV file handling
- Lists and Dictionaries
- Functions
- Loops
- Conditional statements

## How to Run

Make sure Python is installed, then run:

```bash
python3 work.py
```

The program will display a menu where you can add, search, match, view, and claim lost and found items.
