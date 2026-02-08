class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''

    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.
    '''

    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None):
        # If no root exists
        if self.root is None:
            print("❌ No team lead exists. Add a root first.")
            return

        # Start recursion at root
        if current_node is None:
            current_node = self.root

        # Found the manager
        if current_node.name == manager_name:
            if side == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the LEFT of {manager_name}")
                else:
                    print("❌ LEFT side already occupied.")
            elif side == "right":
                if current_node.right is None:
                    current_node.right = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the RIGHT of {manager_name}")
                else:
                    print("❌ RIGHT side already occupied.")
            else:
                print("❌ Side must be 'left' or 'right'")
            return

        # Recursively search left and right
        if current_node.left:
            self.insert(manager_name, employee_name, side, current_node.left)
        if current_node.right:
            self.insert(manager_name, employee_name, side, current_node.right)

    def print_tree(self, node=None, level=0):
        # Start from root
        if node is None:
            if level == 0:
                node = self.root
                if node is None:
                    print("Tree is empty.")
                    return
            else:
                return

        # Print current node
        print("  " * level + "- " + node.name)

        # Recursively print children
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)


# Test your code here
# Example quick test (optional)
# tree = TeamTree()
# tree.root = EmployeeNode("Jordan")
# tree.insert("Jordan", "Riley", "left")
# tree.insert("Jordan", "Taylor", "right")
# tree.insert("Riley", "Morgan", "left")
# tree.insert("Riley", "Dana", "right")
# tree.print_tree()


# CLI functionality
def company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ")
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            side = side.lower()
            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break
        else:
            print("❌ Invalid option. Try again.")
