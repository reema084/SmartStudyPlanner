class PerformanceAgent:

    def analyze(self, completed, total):

        progress = int((completed / total) * 100)

        if progress == 100:
            message = "🏆 Excellent! You completed all today's tasks."

        elif progress >= 75:
            message = "🌟 Great Job! Keep going."

        elif progress >= 50:
            message = "👍 Good Progress. Try to complete the remaining tasks."

        elif progress >= 25:
            message = "📚 You're getting started. Stay consistent."

        else:
            message = "⚠️ You need to focus more on today's study."

        return progress, message