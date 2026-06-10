class ExternalThreatIntelAgent:

    def analyze(self, transaction, external_threats):

        merchant_id = transaction["merchant_id"]

        for threat in external_threats:
            if threat["merchant_id"] == merchant_id:
                return {
                    "agent": "ExternalThreatIntelAgent",
                    "external_alert": threat
                }

        return {
            "agent": "ExternalThreatIntelAgent",
            "external_alert": None
        }