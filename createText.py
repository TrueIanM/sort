# Script to format a JSON question set into a nicely structured text file.
# Each question is numbered, and answer choices are indented and labeled A-D.

import json

# Load questions from JSON file
arr = json.load(open("jsonnn/pof.json"))
num = 1
text = ''
space = ''

def preety(val):
    """Indent multiline strings after the first line for neat formatting."""
    valarr = val.split('\n')
    formated = valarr[0]
    for index in range(1, len(valarr)):
        formated += "\n     " + valarr[index]
    return formated    

# Process each question
for item in arr:
    # Skip questions referring to annex
    if "For this question use annex" in item['question'] or "For this question, use Annex " in item['question']:
        continue

    space = '     '

    # Adjust spacing for numbering
    if num < 10:
        first = '  '
    elif num < 100:
        first = ' '
    else:
        first = ''

    # Build formatted text
    text += str(num) + "." + first + preety(item['question']) + '\n'
    text += space + 'A) ' + preety(item['answer']) + '\n'
    text += space + 'B) ' + preety(item['choiceone']) + '\n'
    text += space + 'C) ' + preety(item['choicetwo'])

    # Optional D choice
    try:
        text += '\n' + space + 'D) ' + preety(item['choicethree']) + "\n\n\n"
    except:
        text += "\n\n\n"

    num += 1
    if num == 201:
        break

# Write formatted text to file
with open("pof.txt", "w") as f:
    f.write(text)
