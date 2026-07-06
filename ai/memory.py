# ==========================================================
# S_T_R_I_K_E
# File : ai/memory.py
# ==========================================================

import json
import os
import threading
from datetime import datetime
from typing import Any, Dict, List, Optional


class Memory:

    def __init__(self, memory_file: str = "data/memory.json"):

        self.memory_file = memory_file
        self.lock = threading.Lock()

        self.data = {
            "profile": {},
            "conversation": [],
            "facts": {},
            "notes": [],
            "preferences": {},
            "tasks": [],
            "variables": {}
        }

        self._create_folder()
        self._load()

    # ======================================================
    # INTERNAL
    # ======================================================

    def _create_folder(self):

        folder = os.path.dirname(self.memory_file)

        if folder and not os.path.exists(folder):
            os.makedirs(folder)

    def _load(self):

        if not os.path.exists(self.memory_file):
            self.save()
            return

        try:

            with open(
                self.memory_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.data = json.load(file)

        except Exception:

            self.data = {
                "profile": {},
                "conversation": [],
                "facts": {},
                "notes": [],
                "preferences": {},
                "tasks": [],
                "variables": {}
            }

            self.save()

    # ======================================================
    # SAVE
    # ======================================================

    def save(self):

        with self.lock:

            with open(
                self.memory_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

    # ======================================================
    # PROFILE
    # ======================================================

    def set_profile(self, key: str, value: Any):

        self.data["profile"][key] = value
        self.save()

    def get_profile(
        self,
        key: str,
        default=None
    ):

        return self.data["profile"].get(key, default)

    def profile(self):

        return self.data["profile"]

    # ======================================================
    # VARIABLES
    # ======================================================

    def set(self, key: str, value: Any):

        self.data["variables"][key] = value
        self.save()

    def get(
        self,
        key: str,
        default=None
    ):

        return self.data["variables"].get(
            key,
            default
        )

    def delete(self, key: str):

        if key in self.data["variables"]:
            del self.data["variables"][key]
            self.save()

    def clear_variables(self):

        self.data["variables"] = {}
        self.save()

    # ======================================================
    # FACTS
    # ======================================================

    def remember(self, key: str, value: Any):

        self.data["facts"][key] = value
        self.save()

    def recall(
        self,
        key: str,
        default=None
    ):

        return self.data["facts"].get(
            key,
            default
        )

    def forget(self, key: str):

        if key in self.data["facts"]:
            del self.data["facts"][key]
            self.save()

    def all_facts(self):

        return self.data["facts"]

    # ======================================================
    # NOTES
    # ======================================================

    def add_note(self, note: str):

        self.data["notes"].append({

            "note": note,

            "time":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        })

        self.save()

    def notes(self):

        return self.data["notes"]

    def remove_note(self, index: int):

        if 0 <= index < len(self.data["notes"]):

            self.data["notes"].pop(index)

            self.save()

    def clear_notes(self):

        self.data["notes"] = []

        self.save()
        # ======================================================
    # CONVERSATION
    # ======================================================

    def add_conversation(
        self,
        role: str,
        message: str
    ):

        self.data["conversation"].append({

            "role": role,

            "message": message,

            "time":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        })

        self.save()

    def conversation(self):

        return self.data["conversation"]

    def last_message(self):

        if not self.data["conversation"]:
            return None

        return self.data["conversation"][-1]

    def last_messages(
        self,
        amount: int = 10
    ):

        return self.data["conversation"][-amount:]

    def clear_conversation(self):

        self.data["conversation"] = []

        self.save()

    # ======================================================
    # TASKS
    # ======================================================

    def add_task(self, task: str):

        self.data["tasks"].append({

            "task": task,

            "completed": False,

            "created":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        })

        self.save()

    def tasks(self):

        return self.data["tasks"]

    def complete_task(self, index: int):

        if 0 <= index < len(self.data["tasks"]):

            self.data["tasks"][index]["completed"] = True

            self.save()

    def remove_task(self, index: int):

        if 0 <= index < len(self.data["tasks"]):

            self.data["tasks"].pop(index)

            self.save()

    def clear_tasks(self):

        self.data["tasks"] = []

        self.save()

    # ======================================================
    # PREFERENCES
    # ======================================================

    def set_preference(
        self,
        key: str,
        value
    ):

        self.data["preferences"][key] = value

        self.save()

    def preference(
        self,
        key,
        default=None
    ):

        return self.data["preferences"].get(
            key,
            default
        )

    def preferences(self):

        return self.data["preferences"]

    def remove_preference(self, key):

        if key in self.data["preferences"]:

            del self.data["preferences"][key]

            self.save()

    def clear_preferences(self):

        self.data["preferences"] = {}

        self.save()

    # ======================================================
    # SEARCH
    # ======================================================

    def search(self, keyword: str):

        keyword = keyword.lower()

        result = []

        for item in self.data["conversation"]:

            if keyword in item["message"].lower():

                result.append(item)

        for item in self.data["notes"]:

            if keyword in item["note"].lower():

                result.append(item)

        for key, value in self.data["facts"].items():

            if keyword in key.lower():

                result.append({

                    "fact": key,

                    "value": value

                })

            elif keyword in str(value).lower():

                result.append({

                    "fact": key,

                    "value": value

                })

        return result

    # ======================================================
    # IMPORT / EXPORT
    # ======================================================

    def export(self, filename):

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(

                self.data,

                file,

                indent=4,

                ensure_ascii=False

            )

    def import_memory(self, filename):

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            self.data = json.load(file)

        self.save()

    # ======================================================
    # RESET
    # ======================================================

    def reset(self):

        self.data = {

            "profile": {},

            "conversation": [],

            "facts": {},

            "notes": [],

            "preferences": {},

            "tasks": [],

            "variables": {}

        }

        self.save()

    # ======================================================
    # STATISTICS
    # ======================================================

    def statistics(self):

        return {

            "profiles":
                len(self.data["profile"]),

            "facts":
                len(self.data["facts"]),

            "notes":
                len(self.data["notes"]),

            "tasks":
                len(self.data["tasks"]),

            "conversation":
                len(self.data["conversation"]),

            "preferences":
                len(self.data["preferences"]),

            "variables":
                len(self.data["variables"])

        }

    # ======================================================
    # MAGIC METHOD
    # ======================================================

    def __contains__(self, key):

        return key in self.data["facts"]

    def __len__(self):

        return (

            len(self.data["conversation"])

            + len(self.data["facts"])

            + len(self.data["notes"])

            + len(self.data["tasks"])

        )

    def __str__(self):

        stats = self.statistics()

        return (

            "Memory("

            f"Conversation={stats['conversation']}, "

            f"Facts={stats['facts']}, "

            f"Notes={stats['notes']}, "

            f"Tasks={stats['tasks']}"

            ")"

        )
    