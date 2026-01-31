# from typing import Dict, Any
# from uuid import uuid4

# from app.core.router import route_agents
# from app.agents.registry import agent_registry
# from app.agents.aggregator_agent import AggregatorAgent
# from app.memory.memory_manager import MemoryManager
# from app.logging.trace_logger import TraceLogger


# class Orchestrator:
#     """
#     Central orchestrator coordinating agent execution with full traceability.
#     """

#     def __init__(self):
#         self.memory = MemoryManager()
#         self.aggregator = AggregatorAgent()
#         self.logger = TraceLogger()

#     def run(self, query: str) -> Dict[str, Any]:
#         """
#         Execute a multi-agent workflow for a given query.
#         """

#         task_id = str(uuid4())

#         # ---- Log task start ----
#         self.logger.log(
#             task_id=task_id,
#             source="Orchestrator",
#             message="Task started"
#         )

#         # 1. Decide which agents to run
#         selected_agent_names = route_agents(query)

#         self.logger.log(
#             task_id=task_id,
#             source="Router",
#             message=f"Agents selected: {selected_agent_names}"
#         )

#         agent_outputs: Dict[str, Dict[str, Any]] = {}

#         # 2. Execute agents
#         for agent_name in selected_agent_names:
#             agent = agent_registry.get(agent_name)

#             if not agent:
#                 self.logger.log(
#                     task_id,
#                     "Registry",
#                     f"Agent {agent_name} not found"
#                 )
#                 continue

#             self.logger.log(
#                 task_id,
#                 agent_name,
#                 "Execution started"
#             )

#             result = agent.run(
#                 task_id=task_id,
#                 query=query,
#                 memory=self.memory.get_task_memory(task_id)
#             )

#             # Save output to memory
#             self.memory.save_agent_output(task_id, agent_name, result)
#             agent_outputs[agent_name] = result

#             self.logger.log(
#                 task_id,
#                 agent_name,
#                 "Execution completed"
#             )

#         # 3. Aggregate results
#         self.logger.log(
#             task_id,
#             "Aggregator",
#             "Aggregation started"
#         )

#         final_result = self.aggregator.aggregate(agent_outputs)

#         self.logger.log(
#             task_id,
#             "Aggregator",
#             "Aggregation completed"
#         )

#         return {
#             "task_id": task_id,
#             "agents_used": selected_agent_names,
#             "final_output": final_result,
#             "logs": self.logger.get_logs(task_id)
#         }



import asyncio
from typing import Dict, Any
from uuid import uuid4

from app.core.router import route_agents
from app.agents.registry import agent_registry
from app.agents.aggregator_agent import AggregatorAgent
from app.memory.memory_manager import MemoryManager
from app.logging.trace_logger import TraceLogger


class Orchestrator:
    def __init__(self):
        self.memory = MemoryManager()
        self.aggregator = AggregatorAgent()
        self.logger = TraceLogger()

    def run(self, query: str) -> Dict[str, Any]:
        task_id = str(uuid4())

        asyncio.run(self.logger.log(task_id, "Orchestrator", "Task started"))

        agents = route_agents(query)
        asyncio.run(self.logger.log(task_id, "Router", f"Agents selected: {agents}"))

        outputs = {}

        for agent_name in agents:
            agent = agent_registry.get(agent_name)
            asyncio.run(self.logger.log(task_id, agent_name, "Execution started"))

            result = agent.run(task_id, query, self.memory.get_task_memory(task_id))
            outputs[agent_name] = result

            asyncio.run(self.logger.log(task_id, agent_name, "Execution completed"))

        asyncio.run(self.logger.log(task_id, "Aggregator", "Aggregation started"))
        final_output = self.aggregator.aggregate(outputs)
        asyncio.run(self.logger.log(task_id, "Aggregator", "Aggregation completed"))

        return {
            "task_id": task_id,
            "agents_used": agents,
            "final_output": final_output
        }
