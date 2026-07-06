# ==========================================================
# S_T_R_I_K_E
# File : ai/commands.py
# ==========================================================

import os
import subprocess
import webbrowser
import platform
import shutil
from datetime import datetime

from ai.logger import logger
from ai.memory import Memory


class CommandResult:

    def __init__(

        self,

        success=False,

        message="",

        data=None

    ):

        self.success = success
        self.message = message
        self.data = data

    def __bool__(self):

        return self.success

    def __str__(self):

        return self.message


class CommandManager:

    def __init__(self):

        self.memory = Memory()

        self.commands = {}

        self.alias = {}

        self._register_builtin()

    # =====================================================
    # REGISTER
    # =====================================================

    def register(

        self,

        name,

        callback,

        aliases=None

    ):

        self.commands[name.lower()] = callback

        if aliases:

            for item in aliases:

                self.alias[item.lower()] = name.lower()

    # =====================================================
    # EXECUTE
    # =====================================================

    def execute(

        self,

        text

    ) -> CommandResult:

        if not text:

            return CommandResult(

                False,

                "Empty command."

            )

        text = text.strip()

        self.memory.add_conversation(

            "user",

            text

        )

        logger.command(text)

        parts = text.split()

        command = parts[0].lower()

        args = parts[1:]

        if command in self.alias:

            command = self.alias[command]

        if command not in self.commands:

            return CommandResult(

                False,

                "Unknown command."

            )

        try:

            return self.commands[command](args)

        except Exception as e:

            logger.exception(e)

            return CommandResult(

                False,

                str(e)

            )

    # =====================================================
    # BUILTIN
    # =====================================================

    def _register_builtin(self):

        self.register(

            "help",

            self.help_command,

            ["?"]

        )

        self.register(

            "time",

            self.time_command

        )

        self.register(

            "date",

            self.date_command

        )

        self.register(

            "clear",

            self.clear_memory

        )

        self.register(

            "remember",

            self.remember

        )

        self.register(

            "recall",

            self.recall

        )

        self.register(

            "open",

            self.open_command

        )

        self.register(

            "website",

            self.website_command

        )

        self.register(

            "system",

            self.system_command

        )

    # =====================================================
    # HELP
    # =====================================================

    def help_command(

        self,

        args

    ):

        text = "\n".join(

            sorted(

                self.commands.keys()

            )

        )

        return CommandResult(

            True,

            text

        )

    # =====================================================
    # TIME
    # =====================================================

    def time_command(

        self,

        args

    ):

        now = datetime.now()

        return CommandResult(

            True,

            now.strftime(

                "%H:%M:%S"

            )

        )

    # =====================================================
    # DATE
    # =====================================================

    def date_command(

        self,

        args

    ):

        now = datetime.now()

        return CommandResult(

            True,

            now.strftime(

                "%d %B %Y"

            )

        )

    # =====================================================
    # MEMORY
    # =====================================================

    def remember(

        self,

        args

    ):

        if len(args) < 2:

            return CommandResult(

                False,

                "remember <key> <value>"

            )

        key = args[0]

        value = " ".join(

            args[1:]

        )

        self.memory.remember(

            key,

            value

        )

        return CommandResult(

            True,

            "Saved."

        )

    def recall(

        self,

        args

    ):

        if len(args) == 0:

            return CommandResult(

                False,

                "recall <key>"

            )

        value = self.memory.recall(

            args[0]

        )

        if value is None:

            return CommandResult(

                False,

                "Not found."

            )

        return CommandResult(

            True,

            str(value)

        )
        # =====================================================
    # OPEN APPLICATION
    # =====================================================

    def open_command(self, args):

        if len(args) == 0:

            return CommandResult(
                False,
                "open <application>"
            )

        app = " ".join(args).lower()

        builtin = {

            "notepad": "notepad.exe",

            "paint": "mspaint.exe",

            "calculator": "calc.exe",

            "calc": "calc.exe",

            "cmd": "cmd.exe",

            "powershell": "powershell.exe",

            "explorer": "explorer.exe",

            "taskmgr": "taskmgr.exe",

            "registry": "regedit.exe",

            "control": "control.exe"

        }

        if app in builtin:

            try:

                subprocess.Popen(
                    builtin[app]
                )

                logger.system(
                    f"Opened {app}"
                )

                return CommandResult(
                    True,
                    f"{app} opened."
                )

            except Exception as e:

                logger.exception(e)

                return CommandResult(
                    False,
                    str(e)
                )

        executable = shutil.which(app)

        if executable:

            try:

                subprocess.Popen(
                    executable
                )

                return CommandResult(
                    True,
                    f"{app} opened."
                )

            except Exception as e:

                logger.exception(e)

                return CommandResult(
                    False,
                    str(e)
                )

        return CommandResult(
            False,
            "Application not found."
        )

    # =====================================================
    # WEBSITE
    # =====================================================

    def website_command(self, args):

        if len(args) == 0:

            return CommandResult(
                False,
                "website <name>"
            )

        site = args[0].lower()

        websites = {

            "youtube": "https://youtube.com",

            "google": "https://google.com",

            "github": "https://github.com",

            "chatgpt": "https://chat.openai.com",

            "gmail": "https://mail.google.com",

            "drive": "https://drive.google.com",

            "reddit": "https://reddit.com",

            "facebook": "https://facebook.com",

            "instagram": "https://instagram.com",

            "x": "https://x.com",

            "twitter": "https://x.com",

            "linkedin": "https://linkedin.com"

        }

        if site in websites:

            webbrowser.open(
                websites[site]
            )

            return CommandResult(
                True,
                f"Opening {site}"
            )

        if site.startswith("http"):

            webbrowser.open(site)

            return CommandResult(
                True,
                "Website opened."
            )

        webbrowser.open(
            f"https://{site}.com"
        )

        return CommandResult(
            True,
            f"Opening {site}"
        )

    # =====================================================
    # CLEAR MEMORY
    # =====================================================

    def clear_memory(self, args):

        self.memory.clear_conversation()

        return CommandResult(
            True,
            "Conversation cleared."
        )

    # =====================================================
    # SYSTEM
    # =====================================================

    def system_command(self, args):

        info = [

            f"OS : {platform.system()}",

            f"Release : {platform.release()}",

            f"Version : {platform.version()}",

            f"Machine : {platform.machine()}",

            f"Processor : {platform.processor()}"

        ]

        return CommandResult(

            True,

            "\n".join(info)

        )

    # =====================================================
    # EXECUTE SHELL
    # =====================================================

    def shell(self, command):

        try:

            result = subprocess.run(

                command,

                shell=True,

                capture_output=True,

                text=True

            )

            if result.stdout:

                return CommandResult(

                    True,

                    result.stdout

                )

            return CommandResult(

                False,

                result.stderr

            )

        except Exception as e:

            logger.exception(e)

            return CommandResult(

                False,

                str(e)

            )

    # =====================================================
    # COMMAND LIST
    # =====================================================

    def command_list(self):

        return sorted(

            list(

                self.commands.keys()

            )

        )

    # =====================================================
    # HAS COMMAND
    # =====================================================

    def has_command(self, name):

        name = name.lower()

        return (

            name in self.commands

            or

            name in self.alias

        )

    # =====================================================
    # MAGIC METHOD
    # =====================================================

    def __len__(self):

        return len(

            self.commands

        )

    def __contains__(self, item):

        return self.has_command(item)

    def __str__(self):

        return (

            f"CommandManager("

            f"{len(self.commands)} commands)"

        )


commands = CommandManager()