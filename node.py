import threading
from threading import Thread

class NodeInfo:
    """
    NodeInfo is a data class that holds information about a node,
    including its stop event, task queue, database, and node ID.
    """

    def __init__(self, stop_event: threading.Event, task_queue: list[str], database: list[str], node_id: str):
        self.stop_event = stop_event
        self.task_queue = task_queue
        self.database = database
        self.node_id = node_id

def workload(task_queue:list[str], database: list[str], stop_event: threading.Event):
    """
    Simulates the workload of a node by continuously processing tasks from the task queue and adding them to the database.
    The node will stop processing tasks when the stop event is set.

    :param task_queue:
    :param database:
    :param stop_event:
    :return:
    """
    while not stop_event.is_set():
        if not task_queue:
            continue
        task = task_queue.pop()
        database.append(task)


def create_node(node_id: str) -> NodeInfo:
    """
    Creates a new node with the given node_id. The node will have its own task queue and database,
    and a stop event to signal when the node should stop processing tasks.

    :param node_id:
    :return:
    """
    task_queue = []
    database = []
    stop_event = threading.Event()
    thread = Thread(daemon=True, target=workload, args=(task_queue, database, stop_event))
    thread.start()
    return NodeInfo(stop_event, task_queue, database, node_id)