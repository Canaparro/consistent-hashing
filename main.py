from time import sleep

from node_controller import NodeController


def main():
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