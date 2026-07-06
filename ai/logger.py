# ==========================================================
# S_T_R_I_K_E
# File : ai/logger.py
# ==========================================================

import logging
import os
import threading
from datetime import datetime
from logging.handlers import RotatingFileHandler


class StrikeLogger:

    def __init__(

        self,

        log_dir="logs",

        log_name="strike.log",

        level=logging.INFO,

        max_bytes=5 * 1024 * 1024,

        backup_count=5

    ):

        self.log_dir = log_dir
        self.log_name = log_name

        self.level = level

        self.max_bytes = max_bytes

        self.backup_count = backup_count

        self.lock = threading.Lock()

        self.logger = None

        self._create_directory()

        self._initialize_logger()

    # =====================================================
    # INTERNAL
    # =====================================================

    def _create_directory(self):

        if not os.path.exists(self.log_dir):

            os.makedirs(self.log_dir)

    def _initialize_logger(self):

        logger_name = "S_T_R_I_K_E"

        self.logger = logging.getLogger(logger_name)

        self.logger.setLevel(self.level)

        if self.logger.handlers:

            return

        formatter = logging.Formatter(

            "[%(asctime)s] "

            "[%(levelname)s] "

            "%(message)s",

            "%Y-%m-%d %H:%M:%S"

        )

        file_handler = RotatingFileHandler(

            filename=os.path.join(

                self.log_dir,

                self.log_name

            ),

            maxBytes=self.max_bytes,

            backupCount=self.backup_count,

            encoding="utf-8"

        )

        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()

        console_handler.setFormatter(formatter)

        self.logger.addHandler(file_handler)

        self.logger.addHandler(console_handler)

    # =====================================================
    # BASIC LOG
    # =====================================================

    def debug(self, message):

        with self.lock:

            self.logger.debug(message)

    def info(self, message):

        with self.lock:

            self.logger.info(message)

    def warning(self, message):

        with self.lock:

            self.logger.warning(message)

    def error(self, message):

        with self.lock:

            self.logger.error(message)

    def critical(self, message):

        with self.lock:

            self.logger.critical(message)

    def exception(self, exception):

        with self.lock:

            self.logger.exception(exception)

    # =====================================================
    # CUSTOM LOG
    # =====================================================

    def user(self, text):

        self.info(f"[USER] {text}")

    def assistant(self, text):

        self.info(f"[STRIKE] {text}")

    def command(self, text):

        self.info(f"[COMMAND] {text}")

    def voice(self, text):

        self.info(f"[VOICE] {text}")

    def llm(self, text):

        self.info(f"[LLM] {text}")

    def system(self, text):

        self.info(f"[SYSTEM] {text}")

    def startup(self):

        self.info("=" * 60)

        self.info("S_T_R_I_K_E STARTED")

        self.info(

            datetime.now().strftime(

                "%Y-%m-%d %H:%M:%S"

            )

        )

        self.info("=" * 60)

    def shutdown(self):

        self.info("=" * 60)

        self.info("S_T_R_I_K_E CLOSED")

        self.info(

            datetime.now().strftime(

                "%Y-%m-%d %H:%M:%S"

            )

        )

        self.info("=" * 60)
    
        # =====================================================
    # SESSION
    # =====================================================

    def separator(self):

        self.info("-" * 60)

    def empty(self):

        self.info("")

    def title(self, title):

        self.info("=" * 60)

        self.info(title.upper())

        self.info("=" * 60)

    # =====================================================
    # FILE
    # =====================================================

    def clear_log(self):

        path = os.path.join(

            self.log_dir,

            self.log_name

        )

        with open(

            path,

            "w",

            encoding="utf-8"

        ):

            pass

    def read(self):

        path = os.path.join(

            self.log_dir,

            self.log_name

        )

        if not os.path.exists(path):

            return ""

        with open(

            path,

            "r",

            encoding="utf-8"

        ) as file:

            return file.read()

    def last_lines(

        self,

        amount=50

    ):

        content = self.read().splitlines()

        return "\n".join(

            content[-amount:]

        )

    # =====================================================
    # EXPORT
    # =====================================================

    def export(self, filename):

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(

                self.read()

            )

    # =====================================================
    # INFO
    # =====================================================

    def size(self):

        path = os.path.join(

            self.log_dir,

            self.log_name

        )

        if not os.path.exists(path):

            return 0

        return os.path.getsize(path)

    def exists(self):

        path = os.path.join(

            self.log_dir,

            self.log_name

        )

        return os.path.exists(path)

    # =====================================================
    # MAGIC
    # =====================================================

    def __len__(self):

        return len(

            self.read().splitlines()

        )

    def __str__(self):

        return (

            f"StrikeLogger("

            f"log='{self.log_name}', "

            f"lines={len(self)}"

            f")"

        )


logger = StrikeLogger()