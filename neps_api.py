import requests # type: ignore
import json


class Session:
    def __init__(self):
        self._n_exercises_analized = 0
        self.exercises = {"data":[]}
        self.final_data = {}

    def search_exercises(self, page, category):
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
            'category': str(category),  # exercicios de string
            'not_solved': 'false',
        }

        response = requests.get('https://api.neps.academy/programming-exercises', params=params, headers=headers)
        return response.json()


    def get_info(self, id):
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

    def get_submissions(self, id):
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
    
    def _get_all_exercises(self, category, name):
        num_pages = 0
        num_analysed = 0

        temp = self.search_exercises(1, category)
        num_pages = int(temp["pages"])
        num_exercises = int(temp["total"])
        print(f"[+] N. of Pages: {num_pages}")
        print(f"[+] N. of Exercises: {num_exercises}")
        print(f"[+] Extracting data..")

        for pagina in range(1, num_pages+1):
            try:
                search = self.search_exercises(pagina, category)
            except Exception as e:
                print(f"[!] Exception ocurred.. (nothing to worry actually :) )\npage analysed: {pagina}\nException: {e}")
            for exercicio in search["exercises"]:
                try:
                    more_info = self.get_info(exercicio["id"])
                except Exception as e:
                    print(f"[!] Exception ocurred..\npage analysed: {pagina}\nException: {e}")
                self.exercises["data"].append({
                    "difficulty":exercicio["difficulty"],
                    "id": exercicio["id"],
                    "n_solved": exercicio["n_solved"],
                    "title": exercicio["title"],
                    "memory_limit": more_info["memory_limit"],
                    "score": more_info["score"],
                    "text": more_info["text"],
                    "time_limit": more_info["time_limit"],
                    "title": more_info["title"]
                    })
                num_analysed+=1
            
            with open(name, "w") as file:
                json.dump(sessao.exercises, file, indent=4)
            print(f"[+] Looked page {pagina}")
            print(f"[+] Analysed {num_analysed} exercises")

        print(json.dumps(self.exercises, indent=4))


    def _set_more_info(self, nome, n_dest):
        with open(nome, "r") as file:
            exercicios = json.load(file)

        prot_data = {"data":[]}

        for exer in exercicios["data"]:
            respo = self.get_info(exer["id"])
            prot_data["data"].append({
                "id": respo["id"],
                "memory_limit": respo["memory_limit"],
                "score": respo["score"],
                "text": respo["text"],
                "time_limit": respo["time_limit"],
                "title": respo["title"]
            })

            with open(n_dest, "w") as file:
                json.dump(prot_data, file, indent=4)
            print("[+] Updates exercise info")

        
#sessao = Session()
#sessao._get_all_exercises("6", "dados_gerais_string.json")
#sessao._set_more_info("data.json", "teste_more.json")

#with open("data.json", "w") as file:
#    json.dump(sessao.exercises, file, indent=4)

