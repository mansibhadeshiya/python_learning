import requests
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)
    if response.status_code == 200:
        user = response.json()
        print("Name: ", user["name"])
        print("Email: ", user["email"])
        print("City: ", user["address"]["city"])
    else:
        print("API request failed:", response.status_code)
except requests.exceptions.RequestException as error:
    print("API request failed:", error)
