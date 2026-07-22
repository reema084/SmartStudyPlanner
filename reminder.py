from datetime import datetime

class ReminderAgent:

    def remind(self):

        current_time = datetime.now().strftime("%H:%M")

        return f"🕒 Current Time: {current_time}\n\n📚 Don't forget to complete today's study tasks!"