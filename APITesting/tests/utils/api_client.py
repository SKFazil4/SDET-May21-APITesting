import requests

Base_URL = "https://jsonplaceholder.typicode.com"

#GET
def send_get_request(endpoint:str, params:dict|None=None):
    url = f"{Base_URL}{endpoint}"
    response = requests.get(
        url=url,
        params=params
    )

    return response

#POST
def send_post_request(endpoint:str, payload:dict|None=None, headers:dict|None=None):
    url = f"{Base_URL}{endpoint}"
    response = requests.post(
        url=url,
        json=payload,
        headers=headers
    )

    return response

#PUT
def send_put_request(endpoint:str, payload:dict|None=None, headers:dict|None=None):
    url = f"{Base_URL}{endpoint}"
    response = requests.put(
        url=url,
        json=payload,
        headers=headers
    )

    return response

#PUT
def send_patch_request(endpoint:str, payload:dict|None=None, headers:dict|None=None):
    url = f"{Base_URL}{endpoint}"
    response = requests.patch(
        url=url,
        json=payload,
        headers=headers
    )

    return response

#DELETE
def send_delete_request(endpoint:str):
    url = f"{Base_URL}{endpoint}"
    response = requests.delete(
        url=url
    )

    return response