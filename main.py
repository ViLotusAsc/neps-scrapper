import requests # type: ignore
import json


def search_exercises(page):
    headers = {
        'user-agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:142.0) Gecko/20100101 Firefox/142.0',
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'pt-BR,pt;q=0.8,en-US;q=0.5,en;q=0.3',
        'referer': 'https://neps.academy/',
        'origin': 'https://neps.academy',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'priority': 'u=0',
    }

    params = {
        'locale': 'br',
        'search': '',
        'page': str(page),
        'category': '0',  # exercicios de string
        'not_solved': 'false',
    }

    response = requests.get('https://api.neps.academy/programming-exercises', params=params, headers=headers)
    return response.json()


def get_info(id):
    headers = {
        'user-agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:142.0) Gecko/20100101 Firefox/142.0',
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'pt-BR,pt;q=0.8,en-US;q=0.5,en;q=0.3',
        'referer': 'https://neps.academy/',
        'origin': 'https://neps.academy',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site'
    }

    params = {
        'locale': 'br',
    }

    response = requests.get('https://api.neps.academy/programming-exercise/' + str(id), params=params, headers=headers)
    return response.json()

def get_submissions(id):
    headers = {
        'user-agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:142.0) Gecko/20100101 Firefox/142.0',
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'pt-BR,pt;q=0.8,en-US;q=0.5,en;q=0.3',
        'referer': 'https://neps.academy/',
        'origin': 'https://neps.academy',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'priority': 'u=0',
    }

    params = {
        'locale': 'br',
        'exercise_id': str(id),
    }

    response = requests.get('https://api.neps.academy/tables/community-submissions', params=params, headers=headers)
    return response.json()

print(json.dumps(search_exercises(115), indent=4))

