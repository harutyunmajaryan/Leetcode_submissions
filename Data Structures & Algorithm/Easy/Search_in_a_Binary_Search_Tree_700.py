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

        head = root                      #head is the root
        while head is not None:          #while head has children
            if val == head.val:          #if the value equals to the value of the root 
                return head              #then return the root
            elif val < head.val:         #otherwise, if the val is less than the value of the root
                head = head.left         #make the left child a new root
            elif val > head.val:         #otherwise, if the val is greater than the value of the root,
                head = head.right        #make the right child a new root

        return None                      #if we could not find the target in BST, return None which is []
