import requests

URl = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/randomusers"

response = requests.get(URl)

if response.status_code == 200:
    users = response.json()["data"]["data"]
    first_user = users[2]  # Return the first user from the list
else:
    raise Exception(f"Failed to fetch random users. Status code: {response.status_code}")

print(f"Gender: {first_user['gender']}")
print(f"Name: {first_user['name']['title']} {first_user['name']['first']} {first_user['name']['last']}")
print(f"Email: {first_user['email']}")
print(f"Location: {first_user['location']['city']}, {first_user['location']['country']}")
print("-" * 40)




for user in users:
    email = user["email"]
    print("Email:", email)