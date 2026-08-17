from decimal import Decimal

def normalize_country(value: str | None) -> str:
    if value is None or not str(value).strip():
        return "UNKNOWN"
    value = str(value).strip().upper()
    aliases = {"FRANCE": "FR", "FRA": "FR", "UNITED KINGDOM": "GB", "UK": "GB", "GERMANY": "DE", "ITALY": "IT"}
    return aliases.get(value, value[:2])

def net_amount(gross, discount):
    gross = Decimal(str(gross or 0))
    discount = Decimal(str(discount or 0))
    return gross - discount

def valid_order_status(status: str | None) -> bool:
    return status in {"NEW", "PAID", "SHIPPED", "CANCELLED", "RETURNED"}
