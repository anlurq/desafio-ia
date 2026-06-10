from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document


class PolicyRAG:

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        with open("app/knowledge/fraud_policies.md", "r", encoding="utf-8") as file:
            content = file.read()

        policy_blocks = [
            block.strip()
            for block in content.split("---")
            if block.strip()
        ]

        documents = []

        for block in policy_blocks:
            policy_id = block.split(":")[0].replace("#", "").strip()

            decision = "REVIEW"
            if "CHALLENGE" in block:
                decision = "CHALLENGE"
            elif "ESCALATE_TO_HUMAN" in block:
                decision = "ESCALATE_TO_HUMAN"
            elif "BLOCK" in block:
                decision = "BLOCK"

            documents.append(
                Document(
                    page_content=block,
                    metadata={
                        "policy_id": policy_id,
                        "decision": decision,
                        "version": "2025.1",
                        "source": "app/knowledge/fraud_policies.md"
                    }
                )
            )

        self.vectorstore = FAISS.from_documents(
            documents,
            self.embeddings
        )

    def search(self, query, k=1):
        return self.vectorstore.similarity_search(query, k=k)