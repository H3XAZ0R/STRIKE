from datetime import datetime

class Logger:

    @staticmethod
    def log(message):

        time = datetime.now().strftime("%H:%M:%S")

        print(f"[{time}] {message}")