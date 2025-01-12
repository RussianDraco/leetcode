class Solution(object):
    def __init__(self):
        self.targetSum = None
        self.solved = False

    def recursion(self, node, val):
        if self.solved: return
        
        val += node.val

        if node.left == None and node.right == None:
            if val == self.targetSum:
                self.solved = True
                return
            return
        
        if node.left == None:
            self.recursion(node.right, val)
        elif node.right == None:
            self.recursion(node.left, val)
        else:
            self.recursion(node.right, val)
            self.recursion(node.left, val)

    def hasPathSum(self, root, targetSum):
        if root == None: return False

        self.targetSum = targetSum
        self.recursion(root, 0)
        return self.solved