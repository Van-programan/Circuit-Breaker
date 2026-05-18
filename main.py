import time
from src.clients.api_client import ApiClient
from src.core.circuit_breaker import CircuitBreaker
from src.clients.client import Client
from src.core.exceptions import *

cb1 = CircuitBreaker("Service A", max_fail_count=4, recovery_timeout=5)
api_client = ApiClient(cb1)
client = Client("http://localhost:5000", api_client)


for i in range(20):
    print(f"\n--- Запрос {i + 1} ---")

    try:
        result = client.get_data_request()
    except MyApiException as e:
        print(e)

    time.sleep(2)