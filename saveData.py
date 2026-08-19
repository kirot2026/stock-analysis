import json
def save_json(dic,filename):
    with open(filename,'w') as jsonfile:
        json.dump(dic,jsonfile,ensure_ascii=False,indent=4)
