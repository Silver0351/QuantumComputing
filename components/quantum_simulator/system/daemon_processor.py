"""Background daemon processor for system monitoring"""
import threading
import queue
import re
import logging
from typing import Dict, Any, Callable

logger = logging.getLogger(__name__)

class Daemon:
    def __init__(self):
        """Initialize the daemon processor."""
        self.running = threading.Event()
        self.instruction_queue = queue.Queue()
        self.parameters: Dict[str, Any] = {}
        self.tasks: Dict[str, Callable] = {}

    def start(self):
        """Start the daemon thread."""
        try:
            if not self.running.is_set():
                self.running.set()
                self.thread = threading.Thread(target=self._run, daemon=True)
                self.thread.start()
                logger.info("Daemon started")
        except Exception as e:
            logger.error(f"Failed to start daemon: {str(e)}")
            raise

    def stop(self):
        """Stop the daemon thread."""
        try:
            self.running.clear()
            self.thread.join()
            logger.info("Daemon stopped")
        except Exception as e:
            logger.error(f"Failed to stop daemon: {str(e)}")

    def _run(self):
        """Main daemon execution loop."""
        while self.running.is_set():
            try:
                instruction, data = self.instruction_queue.get(timeout=1)
                self.execute_instruction(instruction, data)
            except queue.Empty:
                continue
            except Exception as e:
                logger.error(f"Error in daemon execution: {str(e)}")

    def execute_instruction(self, instruction: str, data: Any):
        """Execute a given instruction with associated data."""
        logger.info(f"Executing: {instruction} with data: {data}")
        try:
            if instruction.startswith("SET "):
                match = re.match(r"SET (\w+) (.+)", instruction)
                if match:
                    param, value = match.groups()
                    self.parameters[param] = value
                    logger.info(f"Set parameter {param} = {value}")
                else:
                    logger.warning(f"Invalid SET instruction: {instruction}")
            elif instruction.startswith("RUN "):
                task_name = instruction[4:].strip()
                if task_name in self.tasks:
                    logger.info(f"Running task {task_name}")
                    self.tasks[task_name](data)
                else:
                    logger.warning(f"Unknown task: {task_name}")
            elif instruction != "NOOP":
                logger.warning(f"Unknown instruction: {instruction}")
        except Exception as e:
            logger.error(f"Error executing instruction: {str(e)}")

    def add_instruction(self, instruction: str, data: Any):
        """Add an instruction to the queue."""
        if not self.running.is_set():
            logger.warning("Daemon is not running. Instruction not added.")
            return
        self.instruction_queue.put((instruction, data))

    def register_task(self, task_name: str, task_function: Callable):
        """Register a new task with the daemon."""
        self.tasks[task_name] = task_function
