import csv

items = []


# Add a lost or found item
def add_item(item_type):
    name = input("Enter item name: ")
    category = input("Enter item category: ")
    location = input("Enter item location: ")
    contact = input("Enter your contact: ")

    item = {
        "id": len(items) + 1,
        "name": name,
        "category": category,
        "location": location,
        "contact": contact,
        "status": "Open",
        "type": item_type
    }

    items.append(item)

    print("Item added successfully.")


# View all items
def view_items():
    if len(items) == 0:
        print("No items available.")
        return

    print("\n----- ALL ITEMS -----")

    for item in items:
        print(
            "ID:", item["id"],
            "| Type:", item["type"],
            "| Name:", item["name"],
            "| Category:", item["category"],
            "| Location:", item["location"],
            "| Contact:", item["contact"],
            "| Status:", item["status"]
        )


# Search items by category
def search_items():
    category = input("Enter category: ")

    found = False

    for item in items:
        if item["category"].lower() == category.lower() and item["status"] == "Open":
            print(
                "ID:", item["id"],
                "| Type:", item["type"],
                "| Name:", item["name"],
                "| Location:", item["location"]
            )
            found = True

    if found == False:
        print("No items found in this category.")


# Match lost and found items
def match_items():
    found_match = False

    for lost in items:

        if lost["type"] == "Lost" and lost["status"] == "Open":

            for found in items:

                if found["type"] == "Found" and found["status"] == "Open":

                    score = 0

                    # Category = 50 points
                    if lost["category"].lower() == found["category"].lower():
                        score += 50

                    # Location = 30 points
                    if lost["location"].lower() == found["location"].lower():
                        score += 30

                    # Keyword = 20 points
                    lost_words = lost["name"].lower().split()
                    found_name = found["name"].lower()

                    for word in lost_words:
                        if word in found_name:
                            score += 20
                            break

                    if score >= 50:
                        found_match = True

                        print("\n----- MATCH FOUND -----")
                        print("Match Score:", score, "/100")
                        print("Lost Item:", lost["name"])
                        print("Lost ID:", lost["id"])
                        print("Found Item:", found["name"])
                        print("Found ID:", found["id"])
                        print("Finder Contact:", found["contact"])
                        print("----------------------")

    if found_match == False:
        print("No matches found.")


# Claim an item
def claim_item():
    try:
        item_id = int(input("Enter item ID to claim: "))

        for item in items:

            if item["id"] == item_id:

                if item["status"] == "Claimed":
                    print("Item is already claimed.")
                else:
                    item["status"] = "Claimed"
                    print("Item claimed successfully.")

                return

        print("Item ID not found.")

    except ValueError:
        print("Please enter a valid number.")


# Save items to CSV
def save_items():
    with open("items_db.csv", "w", newline="") as file:

        fields = [
            "id",
            "name",
            "category",
            "location",
            "contact",
            "status",
            "type"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(items)

    print("Items saved successfully.")


# Load items from CSV
def load_items():
    try:
        with open("items_db.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                row["id"] = int(row["id"])
                items.append(row)

        print("Previous items loaded.")

    except FileNotFoundError:
        print("No previous database found.")


# Load old data when program starts
load_items()


# Main menu
while True:

    print("\n===== SMART CAMPUS LOST & FOUND =====")

    print("1. Report a Lost Item")
    print("2. Report a Found Item")
    print("3. View All Items")
    print("4. Search Items by Category")
    print("5. Run Match Checker")
    print("6. Claim an Item")
    print("7. Save and Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_item("Lost")

    elif choice == "2":
        add_item("Found")

    elif choice == "3":
        view_items()

    elif choice == "4":
        search_items()

    elif choice == "5":
        match_items()

    elif choice == "6":
        claim_item()

    elif choice == "7":
        save_items()
        print("Program ended.")
        break

    else:
        print("Invalid choice. Please try again.")