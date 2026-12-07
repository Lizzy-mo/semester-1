
import httpx

base_url = "https://dummyjson.com/"

content = "recipe"

url = base_url + content  # API request

response = httpx.get(url)   # API call

print(response.status_code)   # HTTP response

content = response.json()   # JSON data

difficulties = [recipe['ingredients'] for recipe in content ['recipes']]

print(content)
#print(content)
