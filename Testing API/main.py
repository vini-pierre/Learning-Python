import requests

def fetcha_data(endpoint, filters={}):
    url = f"https://rickandmortyapi.com/api/{endpoint}"
    response = requests.get(url, params=filters)

    return response.json() if response.status_code == 200 else None

character = fetcha_data("character", {'name': 'Rick'})

if character:
    print(character)
else:
    print('Faild to fetch data')
