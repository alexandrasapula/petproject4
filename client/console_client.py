import requests

API_URL = "http://127.0.0.1:8000"
token = None


def register():
    username = input("Username: ")
    password = input("Password: ")
    resp = requests.post(f"{API_URL}/auth/register", json={"username": username, "password": password})
    if resp.status_code in (200, 201):
        data = resp.json()
        print(f"User '{data['username']}' registered successfully (ID: {data['id']})")
    else:
        try:
            print("Error:", resp.json())
        except:
            print("Error:", resp.text)


def login():
    global token
    username = input("Username: ")
    password = input("Password: ")
    resp = requests.post(f"{API_URL}/auth/token", data={"username": username, "password": password})
    if resp.status_code == 200:
        token = resp.json()["access_token"]
        print("Logged in successfully")
    else:
        print("Login failed:", resp.json())


def view_recipes():
    resp = requests.get(f"{API_URL}/recipes/")
    if resp.status_code == 200:
        recipes = resp.json()
        if recipes:
            for r in recipes:
                print(f"\nID: {r['id']}")
                print(f"Title: {r['title']}")
                print(f"Steps: {r['steps']}")
                print(f"Calories: {r['calories']}")
                print(f"Ingredients: {', '.join([i['name'] for i in r['ingredients']])}")

                comments_resp = requests.get(f"{API_URL}/comments/{r['id']}")
                if comments_resp.status_code == 200:
                    comments = comments_resp.json()
                    if comments:
                        print("Comments:")
                        for c in comments:
                            username = c['author']['username'] if 'author' in c else 'Unknown'
                            print(f"  {username}: {c['text']}")
                    else:
                        print("No comments yet :(")
                else:
                    print("Error:", comments_resp.text)
        else:
            print("No recipes found")
    else:
        print("Error:", resp.text)


def search_recipes():
    query = input("Enter ingredients (comma separated): ").split(',')
    params = {"ingredients": ",".join([i.strip() for i in query])}
    resp = requests.get(f"{API_URL}/recipes/search", params=params)
    if resp.status_code == 200:
        recipes = resp.json()
        if recipes:
            for r in recipes:
                print(f"\nID: {r['id']}")
                print(f"Title: {r['title']}")
                print(f"Steps: {r['steps']}")
                print(f"Calories: {r['calories']}")
                print(f"Ingredients: {', '.join([i['name'] for i in r['ingredients']])}")
                comments_resp = requests.get(f"{API_URL}/comments/{r['id']}")
                if comments_resp.status_code == 200:
                    comments = comments_resp.json()
                    if comments:
                        print("Comments:")
                        for c in comments:
                            username = c['author']['username'] if 'author' in c else 'Unknown'
                            print(f"  {username}: {c['text']}")
                    else:
                        print("No comments yet :(")
                else:
                    print("Error:", comments_resp.text)
        else:
            print("No recipes found with these ingredients")
    else:
        print("Error:", resp.text)


def add_recipe():
    global token
    if not token:
        print("You must be logged")
        return

    title = input("Title: ")
    steps = input("Steps: ")
    calories = input("Calories: ")
    ingredients = input("Ingredients (comma separated): ").split(',')

    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "title": title,
        "steps": steps,
        "calories": int(calories),
        "ingredients": [i.strip() for i in ingredients]
    }
    resp = requests.post(f"{API_URL}/recipes/", json=data, headers=headers)
    if resp.status_code in (200, 201):
        print("Recipe added successfully")
    else:
        try:
            print("Error:", resp.json())
        except:
            print("Error:", resp.text)


def comment_recipe():
    global token
    if not token:
        print("Guests cannot comment. Please login")
        return

    recipe_id = input("Recipe ID to comment: ")
    comment_text = input("Comment: ")
    headers = {"Authorization": f"Bearer {token}"}
    data = {"text": comment_text}
    resp = requests.post(f"{API_URL}/comments/{recipe_id}", json=data, headers=headers)
    if resp.status_code in (200, 201):
        print("Comment added successfully")
    else:
        try:
            print("Error:", resp.json())
        except:
            print("Error:", resp.text)


def second_menu(is_guest=False):
    while True:
        print("\n--- Menu ---")
        print("1. View recipes")
        print("2. Search recipes")
        if not is_guest:
            print("3. Add recipe")
            print("4. Comment on recipe")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            view_recipes()
        elif choice == "2":
            search_recipes()
        elif choice == "3" and not is_guest:
            add_recipe()
        elif choice == "4" and not is_guest:
            comment_recipe()
        elif choice == "0":
            break
        else:
            print("Invalid option!")


def main_menu():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Enter as Guest")
        print("0. Exit")
        choice = input("Choose: ")

        if choice == "1":
            register()
            second_menu(is_guest=False)
        elif choice == "2":
            login()
            second_menu(is_guest=False)
        elif choice == "3":
            print("Continuing as Guest...")
            second_menu(is_guest=True)
        elif choice == "0":
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main_menu()
