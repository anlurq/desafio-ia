import json
import os

from app.agents.transaction_context_agent import TransactionContextAgent
from app.agents.behavioral_pattern_agent import BehavioralPatternAgent
from app.agents.internal_policy_agent import InternalPolicyAgent
from app.agents.external_threat_intel_agent import ExternalThreatIntelAgent
from app.agents.evidence_aggregation_agent import EvidenceAggregationAgent
from app.agents.decision_arbiter_agent import DecisionArbiterAgent
from app.agents.explainability_agent import ExplainabilityAgent
from app.graphs.fraud_graph import build_fraud_graph


SERVICES_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SERVICES_DIR)


class FraudOrchestrator:

    def __init__(self):

        self.transaction_context_agent = TransactionContextAgent()
        self.behavioral_pattern_agent = BehavioralPatternAgent()
        self.internal_policy_agent = InternalPolicyAgent()
        self.external_threat_intel_agent = ExternalThreatIntelAgent()
        self.evidence_aggregation_agent = EvidenceAggregationAgent()
        self.decision_arbiter_agent = DecisionArbiterAgent()
        self.explainability_agent = ExplainabilityAgent()
        self.fraud_graph = build_fraud_graph()

        self.transactions = self.load_json("data/transactions.json")
        self.customer_behavior = self.load_json("data/customer_behavior.json")
        self.policies = self.load_json("data/fraud_policies.json")
        self.external_threats = self.load_json("data/external_threats.json")

    def load_json(self, relative_path):

        file_path = os.path.join(BASE_DIR, relative_path)

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def get_customer_behavior(self, customer_id):

        for behavior in self.customer_behavior:
            if behavior["customer_id"] == customer_id:
                return behavior

        return None

    def evaluate_transaction(self, transaction_id):

        transaction = None

        for item in self.transactions:
            if item["transaction_id"] == transaction_id:
                transaction = item
                break

        if transaction is None:
            return {
                "error": "Transacción no encontrada"
            }

        customer_behavior = self.get_customer_behavior(
            transaction["customer_id"]
        )

        if customer_behavior is None:
            return {
                "error": "No se encontró comportamiento histórico del cliente"
            }

        initial_state = {
            "transaction": transaction,
            "customer_behavior": customer_behavior,
            "policies": self.policies,
            "external_threats": self.external_threats,
            "agent_route": []
        }

        graph_result = self.fraud_graph.invoke(initial_state)

        decision_result = graph_result["decision_result"]
        policy_result = graph_result["policy_result"]
        external_result = graph_result["external_result"]
        evidence_result = graph_result["evidence_result"]
        explanation_result = graph_result["explanation_result"]
        all_signals = graph_result["all_signals"]
        agent_route = graph_result["agent_route"]

        final_response = {
            "transaction_id": transaction["transaction_id"],
            "customer_id": transaction["customer_id"],
            "decision": decision_result["decision"],
            "confidence": decision_result["confidence"],
            "signals": all_signals,
            "evidence": evidence_result["evidence"],
            "internal_policy_citations": policy_result["matched_policies"],
            "external_threat_citation": external_result["external_alert"],
            "explanation_customer": explanation_result["explanation_customer"],
            "explanation_audit": explanation_result["explanation_audit"],
            "agent_route": agent_route,
            "orchestration_framework": "LangGraph"
        }

        self.save_audit_trail(final_response)

        if (
            decision_result["decision"] == "ESCALATE_TO_HUMAN"
            or
            decision_result["confidence"] < 0.70
        ):
            self.save_hitl_case(final_response)

        return final_response

    def evaluate_all_transactions(self):

        results = []

        for transaction in self.transactions:
            result = self.evaluate_transaction(
                transaction["transaction_id"]
            )
            results.append(result)

        return results

    def save_audit_trail(self, result):

        folder_path = os.path.join(BASE_DIR, "audit_trail")
        os.makedirs(folder_path, exist_ok=True)

        file_name = f'{result["transaction_id"]}_audit.json'
        file_path = os.path.join(folder_path, file_name)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)

    def save_hitl_case(self, result):

        folder_path = os.path.join(BASE_DIR, "hitl_queue")
        os.makedirs(folder_path, exist_ok=True)

        file_name = f'{result["transaction_id"]}_hitl.json'
        file_path = os.path.join(folder_path, file_name)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)