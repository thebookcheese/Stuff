import re

toReplace = {
    "[a]": "banana",
    "[u]": "volcano",
    "[bc]": "cheese",
    "[d]" : "goodbye"
}

string = "How are you on this fine day?"

for key in toReplace:
    print(toReplace)
    a = re.compile(key)
    string = a.sub(toReplace[key], string)

print(string)

        