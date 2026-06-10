class DecisionArbiterAgent:

    def decide(self, signals, matched_policies, external_alert):

        decision = "APPROVE"
        confidence = 0.95

        signal_count = len(signals)

        if signal_count == 0:
            decision = "APPROVE"
            confidence = 0.95

        elif signal_count == 1:
            decision = "CHALLENGE"
            confidence = 0.65

        elif signal_count == 2:
            decision = "CHALLENGE"
            confidence = 0.75

        elif signal_count >= 3:
            decision = "ESCALATE_TO_HUMAN"
            confidence = 0.80

        if external_alert is not None:
            if external_alert["risk_level"] == "HIGH":
                decision = "BLOCK"
                confidence = 0.90

            elif external_alert["risk_level"] == "MEDIUM":
                decision = "ESCALATE_TO_HUMAN"
                confidence = 0.75

        for policy in matched_policies:

            if policy["decision"] == "BLOCK":
                decision = "BLOCK"
                confidence = max(confidence, 0.90)

            elif policy["decision"] == "ESCALATE_TO_HUMAN":
                if decision != "BLOCK":
                    decision = "ESCALATE_TO_HUMAN"
                    confidence = max(confidence, 0.80)

            elif policy["decision"] == "CHALLENGE":
                if decision == "APPROVE":
                    decision = "CHALLENGE"
                    confidence = max(confidence, 0.70)

        return {
            "agent": "DecisionArbiterAgent",
            "decision": decision,
            "confidence": confidence
        }