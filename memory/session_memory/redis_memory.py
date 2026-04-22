import json
import os

FILE_NAME = 'session_store.json'

def save_session(session_id,data):

    store={}

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME,'r') as f:
            try:
                store=json.load(f)
            except:
                store={}

    store[session_id]=data

    with open(FILE_NAME,'w') as f:
        json.dump(store,f)

def get_session(session_id):

    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME,'r') as f:

        try:
            store=json.load(f)
        except:
            return {}

    return store.get(session_id,{})
