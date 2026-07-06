# system/cpu.py

import psutil
from datetime import datetime


class SystemMonitor:
    """
    Membaca informasi sistem secara realtime.
    """

    @staticmethod
    def cpu_usage() -> str:
        """
        Mengembalikan penggunaan CPU dalam persen.
        """
        usage = psutil.cpu_percent(interval=None)
        return f"{usage:.1f}%"

    @staticmethod
    def ram_usage() -> tuple[str, str]:
        """
        Mengembalikan:
        (persentase, used/total)
        """
        memory = psutil.virtual_memory()

        percent = f"{memory.percent:.1f}%"

        used = memory.used / (1024 ** 3)
        total = memory.total / (1024 ** 3)

        detail = f"{used:.2f} GB / {total:.2f} GB"

        return percent, detail

    @staticmethod
    def disk_usage(path: str = "C:\\") -> tuple[str, str]:
        """
        Mengembalikan:
        (persentase, used/total)
        """
        disk = psutil.disk_usage(path)

        percent = f"{disk.percent:.1f}%"

        used = disk.used / (1024 ** 3)
        total = disk.total / (1024 ** 3)

        detail = f"{used:.2f} GB / {total:.2f} GB"

        return percent, detail

    @staticmethod
    def current_time() -> str:
        """
        Format:
        14:30:18
        """
        return datetime.now().strftime("%H:%M:%S")

    @staticmethod
    def current_date() -> str:
        """
        Format:
        Monday, 06 July 2026
        """
        return datetime.now().strftime("%A, %d %B %Y")

    @staticmethod
    def uptime() -> str:
        """
        Mengembalikan uptime sistem.
        Contoh:
        1d 04h 23m
        """
        boot = datetime.fromtimestamp(psutil.boot_time())
        now = datetime.now()

        delta = now - boot

        days = delta.days
        hours = delta.seconds // 3600
        minutes = (delta.seconds % 3600) // 60

        if days > 0:
            return f"{days}d {hours:02d}h {minutes:02d}m"

        return f"{hours:02d}h {minutes:02d}m"

    @staticmethod
    def cpu_count() -> int:
        """
        Jumlah logical CPU.
        """
        return psutil.cpu_count(logical=True)

    @staticmethod
    def cpu_physical() -> int:
        """
        Jumlah physical core.
        """
        return psutil.cpu_count(logical=False)

    @staticmethod
    def cpu_frequency() -> str:
        """
        Frekuensi CPU saat ini.
        """
        freq = psutil.cpu_freq()

        if freq is None:
            return "Unknown"

        return f"{freq.current:.0f} MHz"

    @staticmethod
    def system_info() -> dict:
        """
        Mengembalikan seluruh informasi sistem
        dalam bentuk dictionary.
        """

        ram_percent, ram_detail = SystemMonitor.ram_usage()
        disk_percent, disk_detail = SystemMonitor.disk_usage()

        return {
            "cpu": SystemMonitor.cpu_usage(),
            "ram": ram_percent,
            "ram_detail": ram_detail,
            "disk": disk_percent,
            "disk_detail": disk_detail,
            "time": SystemMonitor.current_time(),
            "date": SystemMonitor.current_date(),
            "uptime": SystemMonitor.uptime(),
            "logical_cpu": SystemMonitor.cpu_count(),
            "physical_cpu": SystemMonitor.cpu_physical(),
            "frequency": SystemMonitor.cpu_frequency(),
        }