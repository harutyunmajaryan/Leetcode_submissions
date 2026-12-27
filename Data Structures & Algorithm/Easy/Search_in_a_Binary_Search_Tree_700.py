class Solution(object):
    def searchBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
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
