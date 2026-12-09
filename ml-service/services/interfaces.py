# This file contains small abstract interfaces following dependency inversion and interface segregation.
from abc import ABC, abstractmethod


class IResumeParser(ABC):
    @abstractmethod
    def parse(self, file_stream) -> str:
        pass


class IClassifier(ABC):
    @abstractmethod
    def classify(self, text: str) -> str:
        pass


class ISkillExtractor(ABC):
    @abstractmethod
    def extract(self, text: str) -> list[str]:
        pass


class IMatcher(ABC):
    @abstractmethod
    def match(self, resume_text: str, job_text: str, category: str, job_category: str) -> dict:
        pass
