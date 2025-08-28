# Question Bank Utility

This tool provides a unified way to clean, process, and format exam question banks stored in JSON files.

## Features

1. Cleaning
   - Removes questions with missing fields.
   - Removes duplicate questions while ignoring spaces and newlines.
2. Property Management

   - Adds a level field automatically:
   - CPL(H) if the question contains “helicopter” or “rotorcraft”. CPL → otherwise.

3. Export

   - Converts JSON questions into a neatly formatted .txt file with numbered questions and answer choices.

4. Counting
   - Prints the number of questions in each JSON file.
   - Displays a grand total across all files.

## Usage

1. Place JSON files into the jsonnn/ directory.
   Each file should contain an array of question objects like:
   {
   "question": "What is lift?",
   "answer": "The upward force...",
   "choiceone": "The downward force...",
   "choicetwo": "The sideways force...",
   "choicethree": "The drag force..."
   }

2. Run the script:
   python question_bank.py
3. Outputs:
   - Cleaned JSON files overwrite the originals in jsonnn/
   - JSON files with "level" are written into level/.
   - A formatted .txt file is generated in output/.
   - Counts are printed to the console.
