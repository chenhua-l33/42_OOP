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
    def __init__(self):
        super().__init__()
        self._name = "Numeric Processor"
        self._processed = 0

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
            self._processed += 1
        else:
            self._storage.extend(str(item) for item in data)
            self._processed += len(data)


class TextProcessor(DataProcessor):
    def __init__(self):
        super().__init__()
        self._name = "Text Processor"
        self._processed = 0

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
            self._processed += 1
        else:
            self._storage.extend(data)
            self._processed += len(data)


class LogProcessor(DataProcessor):
    def __init__(self):
        super().__init__()
        self._name = "Log Processor"
        self._processed = 0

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
            self._processed += 1
        else:
            self._storage.extend(": ".join(item.values()) for item in data)
            self._processed += len(data)


class DataStream:
    def __init__(self):
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for data in stream:
            ingested = False
            for proc in self._processors:
                if proc.validate(data):
                    proc.ingest(data)
                    ingested = True
            if not ingested:
                print("DataStream error - Can’t process "
                      f"element in stream: {data}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
        for proc in self._processors:
            processed = len(proc._storage)
            print(f"{proc._name}: total {proc._processed} items processed, "
                  f"remaining {processed} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===")

    print()
    print("Initialize Data Stream...")
    data_stream = DataStream()
    data_stream.print_processors_stats()

    print()
    stream = ["Hello world", [3.14, -1, 2.71],
              [{"log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"},
               {"log_level": "INFO", "log_message": "User wil is connected"}],
              42, ["Hi", "five"]]
    print("Registering Numeric Processor")
    num_proc = NumericProcessor()
    data_stream.register_processor(num_proc)

    print()
    print(f"Send first batch of data on stream: {stream}")
    data_stream.process_stream(stream)
    data_stream.print_processors_stats()

    print()
    print("Registering other data processors")
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    data_stream.register_processor(text_proc)
    data_stream.register_processor(log_proc)
    print("Send the same batch again")
    data_stream.process_stream(stream)
    data_stream.print_processors_stats()

    print()
    print("Consume some elements from the data processors:"
          " Numeric 3, Text 2, Log 1")
    num_proc.output()
    num_proc.output()
    num_proc.output()
    text_proc.output()
    text_proc.output()
    log_proc.output()
    data_stream.print_processors_stats()
