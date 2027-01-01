class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def search(node,target):
    if node is None:
        return False
    if node==target:
        return True
    if target<node.data:
        return search(node.left,target)
    else:
        return search(node.right,target)
def insert(node,value):
    if node is None:
        return Node(value)
    if value<node.data:
        node.left=insert(node.left,value)
    if value>node.data:
        node.right=insert(node.right,value)
    return node
def delete(node,value):
    if node is None:
        return None
    if value<node.data:
        node.left=delete(node.left,value)
    elif value>node.data:
        node.right=delete(node.right,value)
    else:
        if node.left is None and node.right is None:
            return None
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        goal=node.right
        while goal.left is not None:
            goal=goal.left
        node.data=goal.data
        node.right=delete(node.right,goal.data)
    return node