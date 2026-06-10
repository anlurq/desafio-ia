class BehavioralPatternAgent:

    def analyze(self, transaction, customer_behavior):

        signals = []

        amount = transaction["amount"]
        country = transaction["country"]
        device_id = transaction["device_id"]

        avg_amount = customer_behavior["usual_amount_avg"]

        start_hour, end_hour = customer_behavior["usual_hours"].split("-")

        start_hour = int(start_hour)
        end_hour = int(end_hour)

        transaction_hour = int(
            transaction["timestamp"][11:13]
        )

        if amount > avg_amount * 3:
            signals.append(
                "Monto mayor a 3 veces el promedio habitual"
            )

        if (
            transaction_hour < start_hour
            or
            transaction_hour > end_hour
        ):
            signals.append(
                "Horario fuera del rango habitual"
            )

        if country not in customer_behavior["usual_countries"]:
            signals.append(
                "País no habitual"
            )

        if device_id not in customer_behavior["usual_devices"]:
            signals.append(
                "Dispositivo no habitual"
            )

        return {
            "agent": "BehavioralPatternAgent",
            "signals": signals
        }