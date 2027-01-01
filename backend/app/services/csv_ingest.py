import re
from decimal import Decimal, InvalidOperation


class CsvTransactionParser:
    def __init__(self, default_currency: str = "RUB") -> None:
        self.default_currency = default_currency.upper()

    def _normalize_merchant(self, description: str) -> str:
        cleaned = description.lower().strip()
        cleaned = re.sub(r"\s+", " ", cleaned)
        return cleaned[:255]

    def parse_amount_to_minor(self, raw_amount: str) -> Decimal:
        cleaned = (
            raw_amount.replace("\u00a0", " ").replace(" ", "").replace(",", ".").strip()
        )
        try:
            value = Decimal(cleaned)
        except InvalidOperation as exc:
            raise ValueError(f"Некорректная сумма: {raw_amount!r}") from exc
        return (value * Decimal(100)).quantize(Decimal(1))
