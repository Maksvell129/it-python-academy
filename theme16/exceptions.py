

class BaseHTTPError(Exception):
    def __init__(self, message):
        self.message = message


class NotFoundError(BaseHTTPError):
    status_code = 404


class ConflictError(BaseHTTPError):
    status_code = 409


class InternalServerError(BaseHTTPError):
    status_code = 500

    def __init__(self, message):
        super().__init__(message or "Internal Server Error")