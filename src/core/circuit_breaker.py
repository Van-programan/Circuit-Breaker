import time
from enum import Enum
from .exceptions import *

class CircuitBreakerState(Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"

class CircuitBreaker:
    def __init__(self, name, max_fail_count, recovery_timeout):
        self.name = name
        self.max_fail_count = max_fail_count
        self.recovery_timeout = recovery_timeout

        self.state = CircuitBreakerState.CLOSED
        self.fail_count = 0
        self.last_fail_time = None

    def call(self, func, *args):
        if self.state == CircuitBreakerState.OPEN:
            if time.time() - self.last_fail_time > self.recovery_timeout:
                print(f"{self.name} -- OPEN -> HALF_OPEN")
                self.state = CircuitBreakerState.HALF_OPEN
            else:
                raise CircuitBreakerException(self.name)

        try:
            result = func(*args)

            if self.state == CircuitBreakerState.HALF_OPEN:
                print(f"{self.name} -- HALF_OPEN -> CLOSED")
                self.state = CircuitBreakerState.CLOSED
                self.fail_count = 0

            return result

        except Exception as e:
            self.fail_count += 1
            self.last_fail_time = time.time()

            if self.state == CircuitBreakerState.HALF_OPEN:
                print(f"{self.name} -- HALF_OPEN -> OPEN")
                self.state = CircuitBreakerState.OPEN
            elif self.fail_count >= self.max_fail_count:
                print(f"{self.name} -- CLOSED -> OPEN")
                self.state = CircuitBreakerState.OPEN

            raise ServerException

    def get_state(self):
        return self.state.value