import requests
url= "https://official-joke-api.appspot.com/random_joke"
response = requests.get(url)
data = response.json()
print(f""" (here is a joke for you:
      setup:
      {data['setup']}
      punchline:
      {data['punchline']})""")
    
