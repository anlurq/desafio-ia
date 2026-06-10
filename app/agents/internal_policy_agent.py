from app.rag.policy_rag import PolicyRAG


class InternalPolicyAgent:

    def __init__(self):
        self.policy_rag = PolicyRAG()

    def analyze(self, signals, policies=None, external_alert=None):

        if not signals and external_alert is None:
            return {
                "agent": "InternalPolicyRAGAgent",
                "matched_policies": []
            }

        query_parts = []

        if signals:
            query_parts.extend(signals)

        if external_alert is not None:
            query_parts.append(
                f"Merchant con alerta externa {external_alert['risk_level']}"
            )

        query = ". ".join(query_parts)

        results = self.policy_rag.search(query, k=1)

        matched_policies = []

        for doc in results:
            matched_policies.append({
                "policy_id": doc.metadata["policy_id"],
                "rule": doc.page_content,
                "decision": doc.metadata["decision"],
                "version": doc.metadata["version"],
                "retrieval_method": "RAG_FAISS",
                "retrieval_source": "app/knowledge/fraud_policies.md"
            })

        return {
            "agent": "InternalPolicyRAGAgent",
            "rag_query": query,
            "matched_policies": matched_policies
        }