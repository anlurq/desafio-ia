from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END

from app.agents.transaction_context_agent import TransactionContextAgent
from app.agents.behavioral_pattern_agent import BehavioralPatternAgent
from app.agents.internal_policy_agent import InternalPolicyAgent
from app.agents.external_threat_intel_agent import ExternalThreatIntelAgent
from app.agents.evidence_aggregation_agent import EvidenceAggregationAgent
from app.agents.decision_arbiter_agent import DecisionArbiterAgent
from app.agents.explainability_agent import ExplainabilityAgent


class FraudState(TypedDict, total=False):
    transaction: Dict[str, Any]
    customer_behavior: Dict[str, Any]
    policies: List[Dict[str, Any]]
    external_threats: List[Dict[str, Any]]

    context_result: Dict[str, Any]
    behavior_result: Dict[str, Any]
    policy_result: Dict[str, Any]
    external_result: Dict[str, Any]
    evidence_result: Dict[str, Any]
    decision_result: Dict[str, Any]
    explanation_result: Dict[str, Any]

    all_signals: List[str]
    agent_route: List[str]


transaction_context_agent = TransactionContextAgent()
behavioral_pattern_agent = BehavioralPatternAgent()
internal_policy_agent = InternalPolicyAgent()
external_threat_intel_agent = ExternalThreatIntelAgent()
evidence_aggregation_agent = EvidenceAggregationAgent()
decision_arbiter_agent = DecisionArbiterAgent()
explainability_agent = ExplainabilityAgent()


def transaction_context_node(state: FraudState) -> FraudState:
    result = transaction_context_agent.analyze(state["transaction"])

    return {
        **state,
        "context_result": result,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def behavioral_pattern_node(state: FraudState) -> FraudState:
    result = behavioral_pattern_agent.analyze(
        state["transaction"],
        state["customer_behavior"]
    )

    all_signals = []
    all_signals.extend(state["context_result"]["signals"])
    all_signals.extend(result["signals"])

    return {
        **state,
        "behavior_result": result,
        "all_signals": all_signals,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def internal_policy_node(state: FraudState) -> FraudState:
    result = internal_policy_agent.analyze(
        state["all_signals"],
        state["policies"],
        state["external_result"]["external_alert"]
    )

    return {
        **state,
        "policy_result": result,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def external_threat_node(state: FraudState) -> FraudState:
    result = external_threat_intel_agent.analyze(
        state["transaction"],
        state["external_threats"]
    )

    return {
        **state,
        "external_result": result,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def evidence_aggregation_node(state: FraudState) -> FraudState:
    result = evidence_aggregation_agent.aggregate(
        state["transaction"],
        state["all_signals"],
        state["policy_result"]["matched_policies"],
        state["external_result"]["external_alert"]
    )

    return {
        **state,
        "evidence_result": result,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def decision_arbiter_node(state: FraudState) -> FraudState:
    result = decision_arbiter_agent.decide(
        state["all_signals"],
        state["policy_result"]["matched_policies"],
        state["external_result"]["external_alert"]
    )

    return {
        **state,
        "decision_result": result,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def explainability_node(state: FraudState) -> FraudState:
    result = explainability_agent.explain(
        state["transaction"],
        state["decision_result"]["decision"],
        state["decision_result"]["confidence"],
        state["all_signals"],
        state["policy_result"]["matched_policies"],
        state["external_result"]["external_alert"],
        state["agent_route"]
    )

    return {
        **state,
        "explanation_result": result,
        "agent_route": state.get("agent_route", []) + [result["agent"]]
    }


def build_fraud_graph():
    graph = StateGraph(FraudState)

    # Nodos
    graph.add_node("transaction_context", transaction_context_node)
    graph.add_node("behavioral_pattern", behavioral_pattern_node)
    graph.add_node("external_threat", external_threat_node)
    graph.add_node("internal_policy", internal_policy_node)
    graph.add_node("evidence_aggregation", evidence_aggregation_node)
    graph.add_node("decision_arbiter", decision_arbiter_node)
    graph.add_node("explainability", explainability_node)

    # Inicio
    graph.set_entry_point("transaction_context")

    # Flujo
    graph.add_edge("transaction_context", "behavioral_pattern")
    graph.add_edge("behavioral_pattern", "external_threat")
    graph.add_edge("external_threat", "internal_policy")
    graph.add_edge("internal_policy", "evidence_aggregation")
    graph.add_edge("evidence_aggregation", "decision_arbiter")
    graph.add_edge("decision_arbiter", "explainability")
    graph.add_edge("explainability", END)

    return graph.compile()