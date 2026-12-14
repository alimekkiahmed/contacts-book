import json
student = {"name": "ali", "age": 23, "city": "sukbmi" , "university": "nusa putra" , "course":"eletrical engineering"}
contacts = {}
def search_contact(name):
    if name in contacts:
        return contacts[name]
    else:
        return "not found"
try:
   with open("contacts.json", "r") as f:
             contacts = json.load(f)
except FileNotFoundError:
   contacts = {}
while True:
    name = input("name (q to quit): ").strip().lower()
    if name == "q":
        break
    phone = input("phone: ")
    
    
    
    contacts[name] = phone

for name, phone in contacts.items():
    print(f"{name.title()}: {phone}")

search = input("search for name:").strip().lower()
print(search_contact(search))
print("total contacts:", len(contacts))
remove = input("name to delete:").strip().lower()
if remove in contacts:
   del contacts[remove]
   print("deleted")
else:
   print("not found")
print("total contacts:", len(contacts))
with open("contacts.json", "w") as f:
    json.dump(contacts,f,indent=2)