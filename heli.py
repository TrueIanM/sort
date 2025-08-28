# Script to assign a "level" to questions in JSON files based on keywords.
# Questions containing 'helicopter' or 'rotorcraft' are tagged as "CPL(H)", others as "CPL".

import json
from read_count import getJSONfiles

def question_has_string(question_ob, val):
    """Check if the question text contains a given string (case-insensitive)."""
    return question_ob['question'].lower().find(val.lower()) != -1

def addlevel(file):
    """Read a JSON file, add 'level' to each question based on keywords, and save to 'level/' folder."""
    arr = json.load(open(file))
    new_arr = []

    for ar in arr:
        if question_has_string(ar, 'helicopter') or question_has_string(ar, 'rotorcraft'):
            ar['level'] = 'CPL(H)'
        else:
            ar['level'] = 'CPL'
        new_arr.append(ar)

    json_file = json.dumps(new_arr, indent=4)

    # Save modified file to 'level/' directory using original filename
    with open(f"level/{file.split('\\')[1]}", 'w') as fl:
        fl.write(json_file)

# Process all JSON files from 'jsonnn' directory
for file in getJSONfiles('jsonnn'):
    addlevel(file)
