import json

filepath ="C:\\PlaywrightAPITesting\\python_files\\test_data.json"

with open(filepath,"r") as file:
  data = json.load(file)
  print(data['base_url'])
  print(data["resource"])
  data["token"]="qaclick123"
  data["eid"]=4306
  with open(filepath, "w") as file:
     json.dump(data,file,indent = 4)