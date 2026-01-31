from app.core.orchestrator import Orchestrator
from app.core.task_manager import TaskManager

# Singleton instances (application lifetime)
orchestrator = Orchestrator()
task_manager = TaskManager(orchestrator=orchestrator)
