from planner import generate_plan
from performance import PerformanceAgent
from planner import generate_plan
from reminder import ReminderAgent

class PlannerAgent:

    def create_plan(self, subject, hours, exam):
        return generate_plan(subject, hours, exam)

class Reminder:

    def get_reminder(self):
        reminder = ReminderAgent()
        return reminder.remind()
class Performance:

    def get_result(self, completed, total):

        agent = PerformanceAgent()

        return agent.analyze(completed, total)
class ProgressAgent:

    def calculate(self, completed, total):

        if total == 0:
            return 0

        return int((completed / total) * 100)