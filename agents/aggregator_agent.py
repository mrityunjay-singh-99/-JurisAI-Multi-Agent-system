from typing import Dict, Any


class AggregatorAgent:
    name = "AggregatorAgent"
    role = "Aggregate and synthesize multi-agent outputs"

    def aggregate(self, agent_outputs: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """
        Combine outputs from multiple agents into a single response.

        Args:
            agent_outputs: Dictionary of agent_name -> agent_result

        Returns:
            Final aggregated response
        """

        final_summary = []
        risks = []
        clauses = []
        precedents = []

        for agent_name, output in agent_outputs.items():

            # Collect summaries
            if "summary" in output:
                final_summary.append(f"{agent_name}: {output['summary']}")

            # Collect risks
            if "identified_risks" in output:
                risks.extend(output["identified_risks"])

            # Collect contract clauses
            if "identified_clauses" in output:
                clauses.extend(output["identified_clauses"])

            # Collect case precedents
            if "relevant_cases" in output:
                precedents.extend(output["relevant_cases"])

        aggregated_result = {
            "overall_summary": " ".join(final_summary),
            "identified_clauses": list(set(clauses)),
            "identified_risks": risks,
            "relevant_cases": list(set(precedents))
        }

        return aggregated_result



#========================
# from app.agents.aggregator_agent import AggregatorAgent

# aggregator = AggregatorAgent()

# mock_outputs = {
#     "ContractAgent": {"summary": "Termination clause risky", "identified_clauses": ["Termination"]},
#     "RiskAgent": {"summary": "High financial exposure", "identified_risks": [{"risk": "Penalty"}]},
#     "CaseAgent": {"summary": "Precedents favor employee", "relevant_cases": ["Doe vs XYZ"]}
# }

# print(aggregator.aggregate(mock_outputs))
