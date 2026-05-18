import time
import requests
from ..core.circuit_breaker import CircuitBreaker
from ..core.exceptions import *


class ApiClient:
    def __init__(self, circuit_breaker: CircuitBreaker):
        self.circuit_breaker = circuit_breaker

    @staticmethod
    def _request(url):
        response = requests.get(url)

        if response.status_code == 500:
            raise ServerException

        response.raise_for_status()
        return response.json()

    def do_request(self, url):
        max_retry = 3
        for retry in range(max_retry):
            if retry != 0:
                delay = 2 ** retry
                time.sleep(delay)

            try:
                print(f"Попытка {retry + 1}/{max_retry}")
                result = self.circuit_breaker.call(ApiClient._request, url)
                print("Успех")
                return result

            except CircuitBreakerException:
                raise

            except ServerException:
                print("Ошибка сервера")
                if self.circuit_breaker.get_state() == "open":
                    raise RetryExhaustedException

                if retry == max_retry - 1:
                    raise RetryExhaustedException