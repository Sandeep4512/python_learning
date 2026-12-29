from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/random-user")
def read_random_user():
    return get_random_user()

def get_random_user():
    import requests
    """    
    This function fetches a random user from the Random User API and returns the user data as a dictionary.
    
    """
    url = "https://randomuser.me/api/"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()['results'][0]
    else:
        raise Exception(f"Failed to fetch random user. Status code: {response.status_code}")

              