import requests

def fetch_random_user_freeapi():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url) #sends an https GET request to the url
    data = response.json() #responsds in json format
    #response.json() -> converts this json into a python libraray

    if data["success"] and "data" in data:
        # data["success"] -> "success" = True
        user_data = data["data"]
        username = user_data["login"]["username"]
        country = user_data["location"]["country"]
        return username, country
    else:
        raise Exception("Failed to fetch user data")
    
def main():
    try:
        username, country = fetch_random_user_freeapi()
        print(f"Username: {username} \nCountry: {country}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__": 
    main()




