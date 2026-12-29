import requests

def get_random_user():
   
    url = "https://randomuser.me/api/"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()['results'][0]
    else:
        raise Exception(f"Failed to fetch random user. Status code: {response.status_code}")

def main():
    try:
        user = get_random_user()
        print(f"Gender: {user['gender']}")
        print(f"Name: {user['name']['title']} {user['name']['first']} {user['name']['last']}")
        print(f"Email: {user['email']}")
        print(f"Location: {user['location']['city']}, {user['location']['country']}")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()

