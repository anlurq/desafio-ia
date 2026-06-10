from datetime import datetime


class TransactionContextAgent:

    def analyze(self, transaction):

        signals = []

        amount = transaction["amount"]
        timestamp = transaction["timestamp"]

        hour = datetime.fromisoformat(timestamp).hour

        context = {
            "amount": amount,
            "hour": hour,
            "country": transaction["country"],
            "device_id": transaction["device_id"],
            "merchant_id": transaction["merchant_id"]
        }

        if amount <= 0:
            signals.append("Monto inválido")

        return {
            "agent": "TransactionContextAgent",
            "context": context,
            "signals": signals
        }