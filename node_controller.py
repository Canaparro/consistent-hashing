import bisect
import uuid

import hashing
import node


class NodeController:
    """
    NodeController is responsible for managing the nodes in the hash ring.
    It allows adding and removing nodes, as well as adding tasks to the nodes.
    """

    def __init__(self, virtual_host_count: int):
        """
        Initializes the NodeController with the given nodes hash and virtual host count.

        :param nodes_hash:
        :param virtual_host_count:
        """
        self.nodes_hash = {}
        self.virtual_host_count = virtual_host_count
        self.sorted_node_hashes = []

    def get_real_nodes(self) -> set[node.NodeInfo]:
        """
        This only returns real nodes, no virtual nodes are included in the result.

        :return:
        """
        return set(self.nodes_hash.values())

    def add_node(self):
        """
        Creates a new node and adds it to the hash ring.

        :return:
        """
        node_id = str(uuid.uuid4())
        node_info = node.create_node(node_id)
        self._add_node_to_hashring(node_id, node_info)

    def add_task_to_node(self, task: str):
        """
        Adds a task to the appropriate node in the hash ring based on the hash value of the task.

        :param task:
        :return:
        """
        hash_value = hashing.int_hash(task)
        node = self.get_node_in_ring(hash_value)
        node.task_queue.append(task)

    def _add_node_to_hashring(self, node_id: str, node_info: node.NodeInfo):
        """
        Adds a node to the hash ring by creating virtual nodes for it and adding them to the hash ring.
        To have fast lookups when adding tasks to the nodes, we maintain a sorted list with the hash values of the virtual nodes.
        This allows us to perform a binary search to find the appropriate node for a given task at O(log n).

        :param node_id:
        :param node_info:
        :return:
        """
        for i in range(self.virtual_host_count):
            virtual_node_id = f"{node_id}-virtual-{i}"
            virtual_node_hash = hashing.int_hash(virtual_node_id)
            self.nodes_hash[virtual_node_hash] = node_info
            insertion_index = bisect.bisect_right(self.sorted_node_hashes, virtual_node_hash)
            self.sorted_node_hashes.insert(insertion_index, virtual_node_hash)


    def get_node_in_ring(self, hash_value: int) -> node.NodeInfo:
        """
        Get node in the hash ring for the given hash value.
        The node will always be the first node with a hash value greater than the given hash value.
        If there is no such node, it means that the given hash value is greater than the hash value of all nodes in the ring.
        In that case, we loop around the ring and return the first node.
        
        This is a O(log n) operation, where n is the number of virtual nodes in the ring.

        :param hash_value:
        :return NodeInfo:
        """
        node_index = bisect.bisect_right(self.sorted_node_hashes, hash_value)

        if node_index >= len(self.sorted_node_hashes):
            node_index = 0

        node_hash = self.sorted_node_hashes[node_index]
        return  self.nodes_hash[node_hash]
