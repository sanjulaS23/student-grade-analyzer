# Student Grade Analyzer

A beginner friendly Python project with a console version and a Streamlit web app. Both record student marks and report totals, averages, grades, and pass/fail status.

![Project Demo](screencapture.png) 

## Streamlit app

1. Install Python.
2. Open a terminal in this folder.
3. Install the app dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the web app:

   ```bash
   python -m streamlit run app.py
   ```

Streamlit will open the app in your browser. Enter a name and marks from 0 to 100, then click **Add student**. Student data stays in the app session and clears when you restart the app or click **Clear all students**.

## Console version

Run the original command-line program with:

```bash
python student_grade_analyzer.py
```

## Grading rules

A: 75+, B: 65+, C: 55+, S: 40+, F: below 40. A mark below 40 in any subject means FAIL (grade F).
