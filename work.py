items = []
def add_item(item_type):
    name = input("Enter item name: ")
    category = input("Enter item category: ")
    location = input("Enter item location: ")
    contact = input("Enter your contact information: ")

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
def search_items():
    category = input("Enter category to search: ")

    found = False

    for item in items:
        if item["category"].lower() == category.lower() and item["status"] == "Open":
            print(f"ID: {item['id']} | {item['type']} | {item['name']} | Location: {item['location']}")
            found = True

    if found == False:
        print("No items found in this category.")

def claim_item():
    item_id = int(input("Enter item ID to claim: "))

    for item in items:
        if item["id"] == item_id:
            item["status"] = "Claimed"
            print("Item claimed successfully.")
            return

    print("Item ID not found.")

def match_items():
    for lost in items:
        if lost["type"] == "Lost" and lost["status"] == "Open":

            for found in items:
                if found["type"] == "Found" and found["status"] == "Open":

                    score = 0

                    if lost["category"].lower() == found["category"].lower():
                        score += 50

                    if lost["location"].lower() == found["location"].lower():
                        score += 30

                    lost_words = lost["name"].lower().split()
                    found_name = found["name"].lower()

                    for word in lost_words:
                        if word in found_name:
                            score += 20
                            break

                    if score >= 50:
                        print("\n----- MATCH FOUND -----")
                        print(f"Match Score: {score}/100")
                        print(f"Lost Item: {lost['name']}")
                        print(f"Lost ID: {lost['id']}")
                        print(f"Found Item: {found['name']}")
                        print(f"Found ID: {found['id']}")
                        print(f"Finder Contact: {found['contact']}")
                        print("-----------------------")

while True:
    print("===== SMART CAMPUS LOST & FOUND =====")

    print("1. Report a Lost Item")
    print("2. Report a Found Item")
    print("3. View All Items")
    print("4. Search Items by Category")
    print("5. Run Match Checker")
    print("6. Claim an Item")
    print("7. Save and Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        print("You selected: Report a Lost Item")
        add_item("Lost")

    elif choice == "2":
        print("You selected: Report a Found Item")
        add_item("Found")

    elif choice == "3":
        print("----- All Items -----")
        for item in items:
            print(f"ID: {item['id']} | Name: {item['name']} | Category: {item['category']} | Location: {item['location']} | Contact: {item['contact']} | Status: {item['status']} | Type: {item['type']}")

    elif choice == "4":     
        print("You selected: Search Items by Category")
        search_items()
    
    elif choice == "5":
        print("You selected: Run Match Checker")
        match_items()
    
    elif choice == "6":
        print("You selected: Claim an Item")
        claim_item()
    
    elif choice == "7":
        print("You selected: Save and Exit")
        break
 
    else:
        print("Invalid choice. Please try again.")
    


