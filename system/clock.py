# system/clock.py

from datetime import datetime, timedelta
import time


class Clock:
    """
    Utility class untuk mengelola waktu dan tanggal.
    """

    @staticmethod
    def current_time() -> str:
        """
        Format:
        14:30:45
        """
        return datetime.now().strftime("%H:%M:%S")

    @staticmethod
    def current_date() -> str:
        """
        Format:
        06 July 2026
        """
        return datetime.now().strftime("%d %B %Y")

    @staticmethod
    def current_day() -> str:
        """
        Format:
        Monday
        """
        return datetime.now().strftime("%A")

    @staticmethod
    def current_datetime() -> str:
        """
        Format:
        Monday, 06 July 2026 | 14:30:45
        """
        return datetime.now().strftime("%A, %d %B %Y | %H:%M:%S")

    @staticmethod
    def timestamp() -> float:
        """
        Unix Timestamp.
        """
        return time.time()

    @staticmethod
    def greeting() -> str:
        """
        Salam berdasarkan waktu.
        """

        hour = datetime.now().hour

        if 5 <= hour < 12:
            return "Good Morning"

        elif 12 <= hour < 15:
            return "Good Afternoon"

        elif 15 <= hour < 18:
            return "Good Evening"

        return "Good Night"

    @staticmethod
    def format_time(hour: int, minute: int, second: int = 0) -> str:
        """
        Mengubah angka menjadi format HH:MM:SS
        """

        return f"{hour:02d}:{minute:02d}:{second:02d}"

    @staticmethod
    def format_date(day: int, month: int, year: int) -> str:
        """
        Mengubah angka menjadi format DD/MM/YYYY
        """

        return f"{day:02d}/{month:02d}/{year}"

    @staticmethod
    def seconds_to_hms(seconds: int) -> str:
        """
        Mengubah detik menjadi HH:MM:SS
        """

        return str(timedelta(seconds=seconds))

    @staticmethod
    def countdown_string(total_seconds: int) -> str:
        """
        Format countdown.
        """

        if total_seconds < 0:
            total_seconds = 0

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    @staticmethod
    def stopwatch_string(start_time: float) -> str:
        """
        Menghasilkan waktu stopwatch dari timestamp awal.
        """

        elapsed = int(time.time() - start_time)

        hours = elapsed // 3600
        minutes = (elapsed % 3600) // 60
        seconds = elapsed % 60

        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    @staticmethod
    def get_hour() -> int:
        return datetime.now().hour

    @staticmethod
    def get_minute() -> int:
        return datetime.now().minute

    @staticmethod
    def get_second() -> int:
        return datetime.now().second

    @staticmethod
    def get_year() -> int:
        return datetime.now().year

    @staticmethod
    def get_month() -> int:
        return datetime.now().month

    @staticmethod
    def get_day() -> int:
        return datetime.now().day

    @staticmethod
    def now() -> datetime:
        """
        Mengembalikan objek datetime saat ini.
        """
        return datetime.now()