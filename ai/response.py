# ==========================================================
# S_T_R_I_K_E
# File : ai/response.py
# ==========================================================

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class Response:

    success: bool = True

    message: str = ""

    data: Any = None

    speak: bool = True

    emotion: str = "neutral"

    action: str | None = None

    source: str = "system"

    timestamp: str = field(

        default_factory=lambda:

        datetime.now().strftime(

            "%Y-%m-%d %H:%M:%S"

        )

    )

    # ============================================

    def to_dict(self):

        return {

            "success": self.success,

            "message": self.message,

            "data": self.data,

            "speak": self.speak,

            "emotion": self.emotion,

            "action": self.action,

            "source": self.source,

            "timestamp": self.timestamp

        }

    # ============================================

    @classmethod

    def from_dict(cls, data):

        return cls(

            success=data.get(

                "success",

                True

            ),

            message=data.get(

                "message",

                ""

            ),

            data=data.get(

                "data"

            ),

            speak=data.get(

                "speak",

                True

            ),

            emotion=data.get(

                "emotion",

                "neutral"

            ),

            action=data.get(

                "action"

            ),

            source=data.get(

                "source",

                "system"

            ),

            timestamp=data.get(

                "timestamp"

            )

        )

    # ============================================

    def ok(self):

        return self.success

    def fail(self):

        return not self.success

    # ============================================

    def copy(self):

        return Response(

            success=self.success,

            message=self.message,

            data=self.data,

            speak=self.speak,

            emotion=self.emotion,

            action=self.action,

            source=self.source,

            timestamp=self.timestamp

        )

    # ============================================

    def __bool__(self):

        return self.success

    def __str__(self):

        return self.message
    
    # ==========================================================
# RESPONSE BUILDER
# ==========================================================


class ResponseBuilder:

    @staticmethod
    def success(

        message="",

        data=None,

        speak=True,

        emotion="happy",

        action=None,

        source="system"

    ):

        return Response(

            success=True,

            message=message,

            data=data,

            speak=speak,

            emotion=emotion,

            action=action,

            source=source

        )

    @staticmethod
    def error(

        message,

        data=None,

        speak=True,

        emotion="sad",

        action=None,

        source="system"

    ):

        return Response(

            success=False,

            message=message,

            data=data,

            speak=speak,

            emotion=emotion,

            action=action,

            source=source

        )

    @staticmethod
    def warning(

        message,

        data=None,

        speak=True

    ):

        return Response(

            success=True,

            message=message,

            data=data,

            speak=speak,

            emotion="warning",

            source="system"

        )

    @staticmethod
    def info(

        message,

        data=None

    ):

        return Response(

            success=True,

            message=message,

            data=data,

            speak=False,

            emotion="neutral",

            source="system"

        )

    @staticmethod
    def voice(

        message,

        emotion="neutral"

    ):

        return Response(

            success=True,

            message=message,

            speak=True,

            emotion=emotion,

            source="voice"

        )

    @staticmethod
    def llm(

        message,

        data=None

    ):

        return Response(

            success=True,

            message=message,

            data=data,

            speak=True,

            emotion="thinking",

            source="llm"

        )

    @staticmethod
    def command(

        message,

        action=None,

        data=None

    ):

        return Response(

            success=True,

            message=message,

            data=data,

            speak=True,

            emotion="working",

            action=action,

            source="command"

        )

    @staticmethod
    def memory(

        message,

        data=None

    ):

        return Response(

            success=True,

            message=message,

            data=data,

            speak=False,

            emotion="memory",

            source="memory"

        )


# ==========================================================
# SPECIALIZED RESPONSE
# ==========================================================


class SuccessResponse(Response):

    def __init__(

        self,

        message,

        data=None

    ):

        super().__init__(

            success=True,

            message=message,

            data=data,

            emotion="happy"

        )


class ErrorResponse(Response):

    def __init__(

        self,

        message,

        data=None

    ):

        super().__init__(

            success=False,

            message=message,

            data=data,

            emotion="sad"

        )


class VoiceResponse(Response):

    def __init__(

        self,

        message,

        emotion="neutral"

    ):

        super().__init__(

            success=True,

            message=message,

            speak=True,

            emotion=emotion,

            source="voice"

        )


class LLMResponse(Response):

    def __init__(

        self,

        message,

        data=None

    ):

        super().__init__(

            success=True,

            message=message,

            data=data,

            speak=True,

            emotion="thinking",

            source="llm"

        )


class CommandResponse(Response):

    def __init__(

        self,

        message,

        action=None,

        data=None

    ):

        super().__init__(

            success=True,

            message=message,

            action=action,

            data=data,

            speak=True,

            emotion="working",

            source="command"

        )


class MemoryResponse(Response):

    def __init__(

        self,

        message,

        data=None

    ):

        super().__init__(

            success=True,

            message=message,

            data=data,

            speak=False,

            emotion="memory",

            source="memory"

        )