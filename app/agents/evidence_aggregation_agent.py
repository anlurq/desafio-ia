class EvidenceAggregationAgent:

    def aggregate(
        self,
        transaction,
        signals,
        matched_policies,
        external_alert
    ):

        evidence = {
            "transaction_id": transaction["transaction_id"],
            "customer_id": transaction["customer_id"],
            "signals": signals,
            "matched_policies": matched_policies,
            "external_alert": external_alert
        }

        return {
            "agent": "EvidenceAggregationAgent",
            "evidence": evidence
        }