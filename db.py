import json
import os

class Database:
    def insert(self, name, email, password):
        if not os.path.exists('user.json') or os.path.getsize('user.json') == 0:
            users = {}
        else:
            with open('user.json', 'r') as rf:
                users = json.load(rf)

        if email in users:
            return 0
        else:
            users[email] = [name, password]

        with open('user.json', 'w') as wf:
            json.dump(users, wf,indent = 4) # indent -> in json file its better organize
            return 1


    def search(self,email,password):
        with open('user.json','r') as rf:
            user = json.load(rf)

            if email in user:
                if user[email][1] == password:
                    return 1
                else:
                    return 0
            else:
                return 0                   