from .base import BaseReport
from typing import List, Dict, Any


class ClickBaitReport(BaseReport):
    def generate_report(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        # фильтрация: ctr > 15 и retention_rate < 40
        filtered = [
            row for row in data
            if row.get('ctr') is not None and row.get('retention_rate') is not None
            and row['ctr'] > 15 and row['retention_rate'] < 40
        ]
        sorted_data = sorted(filtered, key=lambda x: x['ctr'], reverse=True)
        result = [{'title': row['title'], 'ctr': row['ctr'], 'retention_rate': row['retention_rate']}
                  for row in sorted_data]
        return result
