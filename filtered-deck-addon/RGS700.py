import json
import requests

URL = 'http://127.0.0.1:8766/create_filtered_deck'

payload = {
    'name': '03-RGS700::04',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::04',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

# ---------
payload = {
    'name': '03-RGS700::05',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::05',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

# ---------
payload = {
    'name': '03-RGS700::06',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::06',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

# ---------
payload = {
    'name': '03-RGS700::07',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::07',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

# ---------
payload = {
    'name': '03-RGS700::08',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::08',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

# ---------
payload = {
    'name': '03-RGS700::09',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::09',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

# ---------
payload = {
    'name': '03-RGS700::10',
    'search': 'deck:Quezako card:1 (is:new OR prop:due<31) tag:RGS700::10',
    'limit': 9999,
}

response = requests.post(URL, json=payload)
response.raise_for_status()
print(json.dumps(response.json(), ensure_ascii=False, indent=2))

