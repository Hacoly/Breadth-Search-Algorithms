def find_par(tree, root, vert):
    # If the vertex is the root returns []
    if root == vert or vert == root:
        return []

    # Start by setting up a stack which will be last in first out
    stack = []
    stack.append(root)

    visited = []
    # While the stack is active
    while stack:

        # Set the current to the top of the stack so its set to the last thing added
        current_node = stack.pop()

        # This checks the tree if the current vertex is a child of the tree from left to right
        for child in tree.get(current_node, [])[::-1]:

            # If the vertex is a child of the current node we then append the current_node aka the parent node
            if vert in child:

                # Appending the parent node to the visited  list
                visited.append(current_node)
                return visited
            # If the vertex isn't one of the child nodes we then put the child node to the stack to be looked at later in the stack to look for the vertex
            else:
                stack.append(child)

    return []

print("Find_Par function")
print(f'{find_par({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A", "D")}')
print(f'{find_par({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A", "A")}')
print("Personal Test cases")
print(f'{find_par({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"]}, "A", "H")}')
print(f'{find_par({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"], "H": ["I"]}, "A", "I")}\n')
def path(tree, root, vert):
    # Starting with the root
    stack = []
    # We add the root to the stack to be visited later
    stack.append(root)

    parent = {root: None}

    # This will keep looping until there are no more nodes left to visit
    while stack:

        # This will save the latest added node from the stack and remove it from the stack
        # in the first iteration this will pop "A" from the stack and make it the current node were looking at
        current_node = stack.pop()

        # If the current node is equal to the vertex given we initialize a path list variable
        # We then start a while loop that runs until the current node has no child
        # Which in the loop appends to path variable to create its path to the vertex
        """It creates the path because if the current_node is equal to the vert then it goes from the current vert which 
        will be the current node and then setting the current node to the parent of that node until it hits no parent
        node which is the root"""
        if current_node == vert:
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = parent[current_node]
            return path

        # This checks the tree if the current vertex is a child of the tree from left to right
        for child in tree.get(current_node, [])[::-1]:

            # If the child is not in the parent variable then we add the child node and set it equal to the current node
            """For example at the start we go through A and we find that B is one of its child nodes so then we add B
            to A because B came from A. Then we add the child to the stack so we can check for child node of that node
            """
            if child not in parent:
                parent[child] = current_node
                stack.append(child)
    return []

print("Path function")
print(path({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A", "D"))
print(path({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A",  "C"))
print(f"{path({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A",  "A")}")

print("Personal Test cases")
print(f'{path({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"]}, "A", "H")}')
print(f'{path({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"], "H": ["I"]}, "A", "I")}\n')
def sub_tree(tree, root, vert):
    # Starting with the vert
    stack = []

    # We add the vert to the stack to be visited because we are using the vertex as a root
    stack.append(vert)

    # Initilize a list to keep track of the order of nodes visited
    visited = []

    # We now initialize the subtree so then we can add the parent and the child node relation to the subtree
    subtree = {}

    # This will keep looping until there are no more nodes left to visit
    while stack:

        # This will save the latest added node from the stack and remove it from the stack
        # in the first iteration this will pop "A" from the stack and make it the current node were looking at
        current_node = stack.pop()

        # We then append the current node as visited
        # in the first iteration this will set node "A" as the first visited node
        visited.append(current_node)

        # We then add the current child nodes of the current node to the subtree
        subtree[current_node] = tree.get(current_node, [])

        # We now iterate through each of the children of the current node
        for child in tree.get(current_node, []):

            # and if the child is not in the visited list we append it to the stack to be looked at later
            if child not in visited:

                # We then append the non visited child to the stack to be looked at later in the stack
                stack.append(child)

    # Returns the subtree
    return subtree

print("Sub_Tree function")
print(sub_tree({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A", "B"))
print(f"{sub_tree({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A",  "C")}")

print("Personal Test cases")
print(f'{sub_tree({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"]}, "A", "A")}')
print(f'{sub_tree({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"]}, "A", "D")}')
print(f'{sub_tree({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"], "H": ["I"]}, "A", "D")}\n')

def pre_DFS(tree, root):
    # Starting with the root
    stack = []
    # We add the root to the stack to be visited later
    stack.append(root)

    # Initilize a list to keep track of the order of nodes visited
    visited = []

    # This will keep looping until there are no more nodes left to visit
    while stack:

        # This will save the latest added node from the stack and remove it from the stack
        # in the first iteration this will pop "A" from the stack and make it the current node were looking at
        current_node = stack.pop()

        # We then append the current node as visited
        # in the first iteration this will set node "A" as the first visited node
        visited.append(current_node)

        # We iterate through the child nodes of the current node from the tree
        # in the first iteration we then look at Node "A's" child nodes in reverse order to go from left to right
        # So it will add "B" first to the stack and then "C" and then when the next iteration goes through
        # It will look at B child nodes first and then if that child node is empty then it will go back to C
        for child in tree.get(current_node, [])[::-1]:

            # We then add the child to the stack so we can then visit that child node in later iterations
            stack.append(child)

    # This will return the visited nodes in pre_DFS order
    return visited

print("Pre_DFS Function")
print(pre_DFS({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A"))
print(f"{pre_DFS({"A": ["B", "C", "D"], "B":[], "C":[], "D":[]}, "A")}")

print("Personal Test cases")
print(f'{pre_DFS({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"]}, "A")}')
print(f'{pre_DFS({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"], "H": ["I"]}, "A")}\n')

def post_DFS(tree, root):

    stack = []
    # First we start by adding a root with a boolean to check if the children have been visited or not. If its false then the children have not been visited
    stack.append((root, False))

    # Initilize a list to keep track of the order of nodes visited
    visited = []

    # This will keep looping until there are no more nodes left to visit
    while stack:

        # Take the top item from the stack
        current_node = stack.pop()

        # This is the node value part of the stack
        node = current_node[0]

        # This is the boolean value of the current_node if it's visited or not
        visited_boolean = current_node[1]

        # If the child node was already visited then we append the node to visited
        if visited_boolean:
            visited.append(node)

        # If the node isn't visited then we first push the node to the stack and then mark that its children are visited
        else:
            # We push the node to the stack and mark it as visited
            stack.append((node, True))

            # We iterate through the child nodes of the current node from the tree
            # in the first iteration we then look at Node "A's" child nodes in reverse order to go from left to right
            # So it will add "B" first to the stack and then "C" and then when the next iteration goes through
            # It will look at B child nodes first and then if that child node is empty then it will go back to C
            for child in tree.get(node, [])[::-1]:
                stack.append((child, False))

    # Return the list of nodes in post-order
    return visited

print("Post_DFS function")
print(post_DFS({"A": ["B", "C"], "B":["D"], "C":[], "D":[]}, "A"))
print(post_DFS({"A": ["B", "C", "D"], "B":[], "C":[], "D":[]}, "A"))

print("Personal Test cases")
print(f'{post_DFS({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"]}, "A")}')
print(f'{post_DFS({"A": ["B", "C", "D"], "B": ["E"], "C": ["F", "G"], "D": ["H"], "H": ["I"]}, "A")}')