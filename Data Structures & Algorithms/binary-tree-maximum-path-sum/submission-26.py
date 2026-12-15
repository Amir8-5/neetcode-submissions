# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        

        self.best = root.val
        def noRoot(curNode) :

            if curNode == None:
                return -1001
            
            if curNode.left == None and curNode.right == None:
                self.best = max(self.best, curNode.val)
                return curNode.val
            
            right = noRoot(curNode.right)
            left = noRoot(curNode.left)
            self.best = max(self.best, curNode.val, curNode.val + left + right, curNode.val+left, curNode.val + right)
            return max(curNode.val, curNode.val + left, curNode.val + right)

            


        # def dfs(cur):

        #     if cur == None:
        #         return -1001

        #     if cur.left == None and cur.right == None:
        #         return cur.val
            
        #     leftNoRoot = noRoot(cur.left)
        #     rightNoRoot = noRoot(cur.right)
        #     left = dfs(cur.left)
        #     right = dfs(cur.right)
        #     return max(cur.val, cur.val + leftNoRoot + rightNoRoot, leftNoRoot, rightNoRoot, left, right, cur.val + leftNoRoot, cur.val + rightNoRoot)
        
        noRoot(root)
        return self.best
