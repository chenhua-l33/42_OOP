from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self):
        self._storage: list[str] = []
        self._rank = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        val = self._storage.pop(0)
        rank = self._rank
        self._rank += 1
        return rank, val


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(isinstance(x, (int, float)) for x in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, (int, float)):
            self._storage.append(str(data))
        else:
            self._storage.extend(str(item) for item in data)


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, str):
            self._storage.append(data)
        else:
            self._storage.extend(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return all(isinstance(k, str) and isinstance(v, str)
                       for k, v in data.items())
        if isinstance(data, list):
            for d in data:
                if not isinstance(d, dict):
                    return False
                if not all(isinstance(d, dict) and isinstance(k, str)
                           and isinstance(v, str) for k, v in d.items()):
                    return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, dict):
            self._storage.append(": ".join(data.values()))
        else:
            self._storage.extend(": ".join(item.values()) for item in data)


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print()

    num_proc = NumericProcessor()
    print("Testing Numeric Processor...")
    print(f"Trying to validate input '42': {num_proc.validate(42)}")
    print(f"Trying to validate input 'Hello': {num_proc.validate("Hello")}")
    try:
        num_proc.ingest("foo")
    except ValueError as e:
        print("Test invalid ingestion of string 'foo' without prior validation"
              f":Got exception: {e}")
    data = [1, 2, 3, 4, 5]
    print(f"Processing data: {data}")
    num_proc.ingest(data)
    print("Extracting 3 values...")
    i = 0
    while i < 3:
        rank, val = num_proc.output()
        print(f"Numeric value {rank}: {val}")
        i += 1

    print()
    print("Testing Text Processor...")
    text_proc = TextProcessor()
    print(f"Trying to validate input '42': {text_proc.validate(42)}")
    data = ["Hello", "Nexus", "World"]
    print(f"Processing data: {data}")
    text_proc.ingest(data)
    print("Extracting 1 value...")
    rank, val = text_proc.output()
    print(f"Text value {rank}: {val}")

    print()
    print("Testing Log Processor...")
    log_proc = LogProcessor()
    print(f"Trying to validate input 'Hello': {log_proc.validate("Hello")}")
    data = [{"log_level": "NOTICE", "log_message": "Connection to server"},
            {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]
    print(f"Processing data: {data}")
    log_proc.ingest(data)
    print("Extracting 2 value...")
    i = 0
    while i < 2:
        rank, val = text_proc.output()
        print(f"Log entry {rank}: {val}")
        i += 1
