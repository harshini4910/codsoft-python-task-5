import json
import re
from difflib import SequenceMatcher

FILE = "smart_contacts.json"

# ---------- MEMORY ----------
def load():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save():
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)

contacts = load()

# ---------- INTELLIGENCE ----------
def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def importance_score(c):
    return (
        c["usage"] * 2 +
        (5 if c["favorite"] else 0) +
        len(c["tags"])
    )

# ---------- CORE ----------
def add_contact():
    name = input("Name: ").title()
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address: ")
    tags = input("Tags: ").split(",")

    # Duplicate detection
    for existing in contacts:
        if similarity(name, existing) > 0.8 or phone == contacts[existing]["phone"]:
            print(f"⚠ Possible duplicate found: {existing}")
            return

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "tags": [t.strip() for t in tags],
        "favorite": False,
        "usage": 0
    }
    save()
    print("✅ Contact added intelligently")

def smart_search():
    query = input("Search naturally (name / phone / email): ").lower()
    results = []

    for name, c in contacts.items():
        score = max(
            similarity(query, name),
            similarity(query, c["phone"]),
            similarity(query, c["email"])
        )
        if score > 0.4:
            results.append((score, name))

    if not results:
        print("❌ No intelligent match found")
        return

    results.sort(reverse=True)
    for _, name in results:
        c = contacts[name]
        c["usage"] += 1
        print(f"\n👤 {name}")
        print(f"📞 {c['phone']}")
        print(f"📧 {c['email']}")
        print(f"⭐ Importance Score: {importance_score(c)}")

    save()

def view_smart():
    ranked = sorted(
        contacts.items(),
        key=lambda x: importance_score(x[1]),
        reverse=True
    )

    print("\n📊 SMART PRIORITY LIST")
    for name, c in ranked:
        print(f"{name} | Score: {importance_score(c)}")

def toggle_favorite():
    name = input("Name: ").title()
    if name in contacts:
        contacts[name]["favorite"] = not contacts[name]["favorite"]
        save()
        print("⭐ Favorite updated")

def analytics():
    print("\n🧠 CONTACT INTELLIGENCE REPORT")
    print("Total contacts:", len(contacts))
    most_used = max(contacts, key=lambda x: contacts[x]["usage"], default=None)
    if most_used:
        print("Most interacted:", most_used)

# ---------- MENU ----------
def menu():
    while True:
        print("""
🤖 SMART CONTACT ASSISTANT
1. Add Contact
2. Smart Search
3. View Priority Contacts
4. Toggle Favorite
5. Analytics
6. Exit
""")
        ch = input("Choice: ")

        if ch == "1": add_contact()
        elif ch == "2": smart_search()
        elif ch == "3": view_smart()
        elif ch == "4": toggle_favorite()
        elif ch == "5": analytics()
        elif ch == "6":
            print("Assistant signing off 👋")
            break
        else:
            print("❌ Invalid input")

menu()