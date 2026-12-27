class Solution(object):
    def searchBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        
        """
        We start from the head or root and check if the val is equal to root.val then we return the whole tree starting from that root.
        Otherwise, we check if the value is less thant he root value we pick the left child of the root and make that child a new root.
        If the value is bigger than the root value, we pick the right child of that root and make a that a new root.
        Keep doing the process until we find the target or hit None node.
        return None([]) if the value is not in the binary search tree.
        """

        head = root
        while head is not None:
            if val == head.val:
                return head
            elif val < head.val:
                head = head.left
            elif val > head.val:
                head = head.right

        return None
