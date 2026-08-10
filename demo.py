
import json
# author=input("enter the author name:")
# available=input("is available:")
# dict={"atomic habbits": {"author": author, "available": available}}
 

# with open ("demo.json","w") as f:
#     json.dump(dict,f,indent=4)
with open ("demo.json","r") as f:
    data=json.load(f)

print(data)
