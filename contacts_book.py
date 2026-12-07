student = {"name": "ali", "age": 23, "city": "sukbmi" , "university": "nusa putra" , "course":"eletrical engineering"}
contacts = {}
def search_contact(name):
    if name in contacts:
        return contacts[name]
    else:
        return "not found"
try:
   file = open("contacts.txt", "r")  
   for line in file:
       line = line.strip()
       if line:
           name, phone = line.split(":")
           contacts[name] = phone
   file.close()
except FileNotFoundError:
    print("no saved conatcts yet")
while True:
    name = input("name (q to quit): ").strip().lower()
    if name == "q":
        break
    phone = input("phone: ")
    
    
    
    contacts[name] = phone

for name, phone in contacts.items():
    print(name, ":" , phone)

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
file = open("contacts.txt", "w")
for name, phone in contacts.items():
    file.write(name + ":" + phone + "\n")
file.close()