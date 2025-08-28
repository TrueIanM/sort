import glob
import json

def getJSONfiles(directory):
    """Return list of JSON files in a directory"""
    return glob.glob(f"{directory}/*.json*")

def remove_json_empty(arr):
    """Remove questions where any critical field is empty"""
    for i in range(len(arr) - 1, -1, -1):
        if arr[i]['question'] == '' or arr[i]['answer'] == '' or arr[i]['choiceone'] == '' or arr[i]['choicetwo'] == '':
            print(f"Removed empty question: {arr[i]['question']}")
            del arr[i]
    return arr

def normalize_string(s):
    """Normalize by stripping spaces/newlines and lowercasing"""
    return s.replace(" ", "").replace("\n", "").lower()

def remove_duplicate_questions(arr):
    """Remove duplicate questions efficiently using a set"""
    seen = set()
    unique = []
    for item in arr:
        q_norm = normalize_string(item['question'])
        if q_norm not in seen:
            seen.add(q_norm)
            unique.append(item)
        else:
            print(f"Duplicate removed: {item['question'][:80]}...")
    return unique

def add_property(name, val, file_name):
    """Add a property to every item in the JSON file"""
    data = json.load(open(file_name))
    for dt in data:
        dt[name] = val
    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)

def clean(file):
    """Clean a JSON file: remove empties + duplicates"""
    data = json.load(open(file))
    arr = remove_json_empty(data)
    arr = remove_duplicate_questions(arr)
    with open(file, "w") as fl:
        json.dump(arr, fl, indent=4)

def count(file):
    """Count number of questions in file and pretty print"""
    arr = json.load(open(file))
    size = len(arr)
    pretty_print(file, f"Size of Questions is {size}")
    return size

def pretty_print(file, size):
    """Pretty print filename with padded message"""
    max_length = 50
    file = file.split('\\')[-1]
    space = max_length - (len(file) + len(size))
    space_string = " " * max(0, space)
    print(file + space_string + size)

# ---------- MAIN EXECUTION ----------

total = 0
for file in getJSONfiles("jsonnn"):
    total += count(file)

print(f"\nTotal Number of Questions is {total}")

# Example check
try:
    arr = json.load(open("tba/check.json"))
    print(arr['question'])
    print(arr['answer'])
except Exception as e:
    print(f"Check file error: {e}")
