import requests

url = "https://api.github.com/users/umair531"
response = requests.get(url, timeout=10)

print("Status:", response.status_code)

if response.status_code == 200:
    data = response.json()
    print("Username:", data["login"])
    print("Public repos:", data["public_repos"])
    print("Created:", data["created_at"])
    print("Followers:", data["followers"])
else:
    print("Request failed")