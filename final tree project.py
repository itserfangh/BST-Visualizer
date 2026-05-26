import tkinter as tk

class Node:
    def __init__(self, data):
        self.Data = data
        self.Right = None
        self.Left = None

class BinaryTree:
    def __init__(self):
        self.Root = None

    def insert(self, data):
        new_node = Node(data)
        if self.Root is None:
            self.Root = new_node
            return
        temp1 = temp2 = self.Root #temp1 = current node / temp2 = parent of current node
        while temp1 is not None:
            temp2 = temp1
            if new_node.Data > temp1.Data:
                temp1 = temp1.Right
            elif new_node.Data < temp1.Data:
                temp1 = temp1.Left
            else:
                return  # Node already exists
        if temp2.Data > data:
            temp2.Left = new_node
        else:
            temp2.Right = new_node

    def search(self, data):
        temp = self.Root
        while temp:
            if data > temp.Data:
                temp = temp.Right
            elif data < temp.Data:
                temp = temp.Left
            else:
                return temp  # Node found
        return None  # Node not found

    def inorder_traversal(self, node=None):
        if node is not None:
            self.inorder_traversal(node.Left)
            print(node.Data, end=' ')
            self.inorder_traversal(node.Right)

    def find_min(self, node):
        current = node
        while current.Left is not None:
            current = current.Left
        return current

    def find_max(self, node):
        current = node
        while current.Right is not None:
            current = current.Right
        return current

    def in_order_successor(self, data):
        target = self.search(data)
        if not target:
            return None  # Node not found

        # Case 1: Node has a right subtree
        if target.Right is not None:
            return self.find_min(target.Right)

        # Case 2: No right subtree, find the successor from ancestors
        successor = None
        ancestor = self.Root
        while ancestor is not None:
            if target.Data < ancestor.Data:
                successor = ancestor
                ancestor = ancestor.Left
            elif target.Data > ancestor.Data:
                ancestor = ancestor.Right
            else:
                break
        return successor

    def in_order_predecessor(self, data):
        target = self.search(data)
        if not target:
            return None  # Node not found

        # Case 1: Node has a left subtree
        if target.Left is not None:
            return self.find_max(target.Left)

        # Case 2: No left subtree, find the predecessor from ancestors
        predecessor = None
        ancestor = self.Root
        while ancestor is not None:
            if target.Data > ancestor.Data:
                predecessor = ancestor
                ancestor = ancestor.Right
            elif target.Data < ancestor.Data:
                ancestor = ancestor.Left
            else:
                break
        return predecessor

    def delete(self, root, data):
        if root is None:
            return root

        if data < root.Data:
            root.Left = self.delete(root.Left, data)
        elif data > root.Data:
            root.Right = self.delete(root.Right, data)
        else:
            # Node with only one child or no child
            if root.Left is None:
                temp = root.Right
                root = None
                return temp
            elif root.Right is None:
                temp = root.Left
                root = None
                return temp

            # Node with two children, get the inorder successor
            temp = self.find_min(root.Right)
            root.Data = temp.Data
            root.Right = self.delete(root.Right, temp.Data)

        return root

    def display_tree_gui(self):
        def draw_node(canvas, node, x, y, x_offset):
            if node is not None:
                canvas.create_oval(x - 20, y - 20, x + 20, y + 20, fill="lightblue")
                canvas.create_text(x, y, text=str(node.Data))

                if node.Left:
                    canvas.create_line(x, y, x - x_offset, y + 60)
                    draw_node(canvas, node.Left, x - x_offset, y + 60, x_offset // 2)

                if node.Right:
                    canvas.create_line(x, y, x + x_offset, y + 60)
                    draw_node(canvas, node.Right, x + x_offset, y + 60, x_offset // 2)

        window = tk.Tk()
        window.title("Binary Tree Visualization")

        canvas = tk.Canvas(window, width=800, height=600, bg="white") 
        canvas.pack()

        draw_node(canvas, self.Root, 400, 50, 200)

        window.mainloop()

if __name__ == '__main__':
    BT = BinaryTree()
    BT.insert(50)
    BT.insert(20)
    BT.insert(30)
    BT.insert(40)
    BT.insert(60)
    BT.insert(3)
    #BT.insert(15)
   # BT.insert(9)
    #BT.insert(20)

    print("Inorder Traversal:", end=" ")
    BT.inorder_traversal(BT.Root)
    print() 

    print("Searching for node with value 3:", "Found" if BT.search(3) else "Not Found")

    print("Minimum value in the tree:", BT.find_min(BT.Root).Data)
    print("Maximum value in the tree:", BT.find_max(BT.Root).Data)

    print("In-order successor of 40:", BT.in_order_successor(40).Data if BT.in_order_successor(40) else "None")
    print("In-order predecessor of 40:", BT.in_order_predecessor(40).Data if BT.in_order_predecessor(40) else "None")

    BT.Root = BT.delete(BT.Root, 20)  # Deleting a node
    print("Inorder Traversal after deleting 20:", end=" ")
    BT.inorder_traversal(BT.Root)
    print()

    print("\nTree Structure:")
    BT.display_tree_gui()
