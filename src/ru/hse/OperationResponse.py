from __future__ import annotations

import base64
from typing import Any, ClassVar

from javaobj import JavaClass, JavaObject, JavaString, dumps, loads


class _BoxedJavaValue(JavaObject):
    value: int | float


def _java_class(
    name: str,
    serial_uid: int,
    field_type: str | None = None,
    superclass: JavaClass | None = None,
) -> JavaClass:
    descriptor = JavaClass()
    descriptor.name = f"java.lang.{name}"
    descriptor.serialVersionUID = serial_uid
    descriptor.flags = 2  # SC_SERIALIZABLE in the Java serialization protocol.
    if field_type is not None:
        descriptor.fields_names = ["value"]
        descriptor.fields_types = [JavaString(field_type)]
    if superclass is not None:
        descriptor.superclass = superclass
    return descriptor


_JAVA_NUMBER = _java_class("Number", -8742448824652078965)
_JAVA_VALUE_TYPES = {
    bool: _java_class("Boolean", -3665804199014368530, "Z"),
    int: _java_class("Long", 4290774380558885855, "J", _JAVA_NUMBER),
    float: _java_class("Double", -9172774392245257468, "D", _JAVA_NUMBER),
}


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: ClassVar[OperationResponse]
    INCORRECT_SESSION_RESPONSE: ClassVar[OperationResponse]
    CONNECTION_ERROR_RESPONSE: ClassVar[OperationResponse]

    def __init__(self, code: int, body: Any = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        return f"{self.code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> OperationResponse:
        code_text, separator, body_text = string.partition("|")
        error_body = string
        try:
            code = int(code_text)
            if separator:
                error_body = body_text
                return cls(code, cls._parse_body(body_text))
            if code >= 0:
                return cls(code)
        except (ValueError, RuntimeError):
            return cls(cls.UNDEFINED_ERROR, error_body)
        return cls(cls.UNDEFINED_ERROR, error_body)

    @classmethod
    def _parse_body(cls, body_text: str) -> Any:
        mode, separator, value = body_text.partition("|")
        if not separator:
            raise ValueError("Missing response separator")
        match int(mode):
            case 1:
                return value
            case 2:
                return cls._response_from_string(value)
            case 3:
                return cls.from_string(value)
            case _:
                raise ValueError("Unknown response mode")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message

    @staticmethod
    def _response_to_string(obj: int | float) -> str:
        try:
            value = _BoxedJavaValue()
            value.classdesc = _JAVA_VALUE_TYPES[type(obj)]
            value.value = obj
            return base64.b64encode(dumps(value)).decode("ascii")
        except Exception as error:
            raise RuntimeError(f"Serialization error: {error}") from error

    @staticmethod
    def _response_from_string(string: str) -> Any:
        try:
            return loads(base64.b64decode(string)).value
        except Exception as error:
            raise RuntimeError(f"Deserialization error: {error}") from error


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
