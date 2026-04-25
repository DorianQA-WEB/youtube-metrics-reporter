from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):
    @abstractmethod
    def generate_report(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        pass
