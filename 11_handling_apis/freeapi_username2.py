import requests

def fetch_random_user_freeapi():
    url = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/books/39"
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        id = user_data["id"]
        author= user_data["volumeInfo"]["authors"][0]
        return id, author
    else:
        raise Exception("Failed to  fetch user data")
    
def main():
    try:
      id, author = fetch_random_user_freeapi()
      print(f"ID: {id} \nAUTHOR:{author}")
    except Exception as e:
        print(str(e))
    

if __name__ == "__main__":
    main()