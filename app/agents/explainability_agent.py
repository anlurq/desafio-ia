class ExplainabilityAgent:

    def explain(
        self,
        transaction,
        decision,
        confidence,
        signals,
        matched_policies,
        external_alert,
        agent_route
    ):

        if decision == "APPROVE":
            explanation_customer = (
                "La transacción fue aprobada porque no presenta "
                "señales relevantes de riesgo."
            )

        elif decision == "CHALLENGE":
            explanation_customer = (
                "La transacción requiere validación adicional "
                "porque presenta señales inusuales."
            )

        elif decision == "BLOCK":
            explanation_customer = (
                "La transacción fue bloqueada preventivamente "
                "por sospecha de fraude."
            )

        else:
            explanation_customer = (
                "La transacción será revisada por un analista "
                "debido a señales que requieren validación humana."
            )

        policy_text = []

        for policy in matched_policies:
            policy_text.append(
                {
                    "policy_id": policy["policy_id"],
                    "rule": policy["rule"],
                    "decision": policy["decision"],
                    "version": policy["version"]
                }
            )

        if external_alert is not None:
            external_text = external_alert["summary"]
        else:
            external_text = "No se encontraron alertas externas relevantes."

        explanation_audit = {
            "transaction_id": transaction["transaction_id"],
            "decision": decision,
            "confidence": confidence,
            "signals_detected": signals,
            "internal_policies_applied": policy_text,
            "external_evidence": external_text,
            "agent_route": agent_route
        }

        return {
            "agent": "ExplainabilityAgent",
            "explanation_customer": explanation_customer,
            "explanation_audit": explanation_audit
        }