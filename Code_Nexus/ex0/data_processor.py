from abc import ABC, abstractmethod
import typing


def DataProcessor(ABC):
    
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        pass

def NumericProcessor(DataProcessor):


def TextProcessor(DataProcessor):


def LogProcessor(DataProcessor):
