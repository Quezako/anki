import json
import requests

URL = 'http://127.0.0.1:8766/create_filtered_deck'
LEVEL_START = 6
LEVEL_END = 10

DECKS = [
    ('05-chuukyuu-2::10-kanji-to-audio', 1),
    ('05-chuukyuu-2::20-kanji-write', 2),
    ('05-chuukyuu-2::30-audio-to-img', 3),
    ('05-chuukyuu-2::40-img-to-audio', 4),
    ('05-chuukyuu-2::50-sentence-audio-ja', 5),
    ('05-chuukyuu-2::60-sentence-fr', 6),
    ('05-chuukyuu-2::45-sentence-kanji', 7),
]


def build_payload(deck_name, card_number, level):
    level_code = f'{level:02d}'
    suffix = f'L{level_code}'
    return {
        'name': f'{deck_name}::{suffix}',
        'search': f'deck:Quezako card:{card_number} (is:new OR prop:due<31) tag:chuukyuu::2::{suffix}',
        'limit': 9999,
    }


for level in range(LEVEL_START, LEVEL_END + 1):
    for deck_name, card_number in DECKS:
        payload = build_payload(deck_name, card_number, level)
        response = requests.post(URL, json=payload)
        response.raise_for_status()
        print(json.dumps(response.json(), ensure_ascii=False, indent=2))
