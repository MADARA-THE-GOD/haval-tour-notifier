import requests 

def check_excursions(url: str):
    response = requests.get(url)
    data = response.json() if response and response.status_code == 200 else None
    if data and data['count'] > 0:
        return True
    return False

def message(url: str):
    response = requests.get(url)
    data = response.json() if response and response.status_code == 200 else None
    
    return f"Вот информация о имеющихся экскурсиях: \n {data['results']}"
