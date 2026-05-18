class MyApiException(Exception):
    pass

class CircuitBreakerException(MyApiException):
    def __init__(self, cb_name: str):
        super().__init__(f"{cb_name} -- OPEN, запрос отклонён")

class ServerException(MyApiException):
    pass

class RetryExhaustedException(MyApiException):
    def __init__(self):
        super().__init__("Исчерпаны все попытки запроса")