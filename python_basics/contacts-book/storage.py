import json,os

DATA_PATH = os.path.join(os.path.dirname(__file__),'contacts.json')

def load_contacts():
    """load contacts from json file"""
    if not os.path.exists(DATA_PATH):
        return []
    try:
        with open(DATA_PATH,'r',encoding='utf-8') as f:
            data = json.load(f)
            if not isinstance(data,list):
                return []
            return data
    except(json.JSONDecodeError,OSError):
        return []

def save_contacts(contacts):
    '''save the contacts list to the json file'''
    with open(DATA_PATH,'w',encoding='utf-8') as f:
        json.dump(contacts,f,ensure_ascii=False,indent=2)