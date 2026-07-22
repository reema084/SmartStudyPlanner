from google import genai
import os
import time

def generate_plan(subject, hours, exam):

    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an AI Study Planner.

Subject: {subject}
Study Hours Per Day: {hours}
Exam Date: {exam}

Create:
1. A 7-day study plan.
2. Four study tasks for today.

Return the response exactly in this format:

Study Plan:
Day 1:
Day 2:
Day 3:
Day 4:
Day 5:
Day 6:
Day 7:

Today's Tasks:
- Task 1
- Task 2
- Task 3
- Task 4
"""

    for attempt in range(3):
        try:
            response = client.models.generate_content(
            model="models/deep-research-pro-preview-12-2025",
            contents=prompt

            )
            return response.text

        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            time.sleep(5)

    return """
Study Plan:

Day 1: Learn Variables and Data Types
Day 2: Practice Loops
Day 3: Functions
Day 4: Lists and Dictionaries
Day 5: File Handling
Day 6: Mini Project
Day 7: Revision and Mock Test

Today's Tasks:
- Learn Variables
- Practice 10 Programs
- Revise Notes
- Solve 5 Quiz Questions
"""