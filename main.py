from time import sleep

from node_controller import NodeController


def main():
    """
    This code demonstrates the usage of consistent hashing with virtual nodes to evenly distribute tasks across multiple nodes.
    It creates a NodeController with a specified number of virtual hosts, adds several nodes to the controller,
    and then adds a large number of tasks to the nodes. Finally, it prints out the number of tasks assigned to each node.

    """
    node_controller = NodeController(virtual_host_count=100)

    for i in range(10):
        node_controller.add_node()

    for i in range(10000):
        task = f"Task {i}"
        node_controller.add_task_to_node(task)

    sleep(1)

    for value in node_controller.get_real_nodes():
        print(f"Node ID: {value.node_id}, Tasks: {len(value.database)}")


if __name__ == "__main__":
    main()