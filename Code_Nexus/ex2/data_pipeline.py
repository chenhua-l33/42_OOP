from abc import ABC, abstractmethod
from typing import Any, Protocol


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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(value for _, value in data))


class JSONExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs = {"\"item_" + str(k) + "\"": "\"" + v + "\"" for k, v in data}
        print("JSON Output:")
        print("{" + ", ".join(pairs) + "}")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            output_l = []
            maxi = len(proc._storage)
            if maxi < nb:
                nb = maxi
            for i in range(nb):
                output_l.append(proc.output())
            plugin.process_output(output_l)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")

    print()
    print("Initialize Data Stream...")
    data_stream = DataStream()

    print()
    data_stream.print_processors_stats()

    print()
    stream = ["Hello world", [3.14, -1, 2.71],
              [{"log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"},
               {"log_level": "INFO", "log_message": "User wil is connected"}],
              42, ["Hi", "five"]]
    print("Registering Processors")
    num_proc = NumericProcessor()
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    data_stream.register_processor(num_proc)
    data_stream.register_processor(text_proc)
    data_stream.register_processor(log_proc)
    print()
    print(f"Send first batch of data on stream: {stream}")
    data_stream.process_stream(stream)
    print()
    data_stream.print_processors_stats()

    print()
    csv_plugin = CSVExportPlugin()
    print("Sending 3 processed data from each processor to a CSV plugin:")
    data_stream.output_pipeline(3, csv_plugin)
    print()
    data_stream.print_processors_stats()

    ano_stream = [21, ["I love AI", "LLMs are wonderful", "Stay healthy"],
                  [{"log_level": "ERROR", "log_message": "500 server crash"},
                   {"log_level": "NOTICE", "log_message":
                    "Certificate expires in 10 days"}],
                  [32, 42, 64, 84, 128, 168], "World hello"]
    print()
    print(f"Send another batch of data: {ano_stream}")
    print()
    data_stream.process_stream(ano_stream)
    data_stream.print_processors_stats()

    print()
    print("Sending 5 processed data from each processor to a JSON plugin:")
    json_plugin = JSONExportPlugin()
    data_stream.output_pipeline(5, json_plugin)

    print()
    data_stream.print_processors_stats()
