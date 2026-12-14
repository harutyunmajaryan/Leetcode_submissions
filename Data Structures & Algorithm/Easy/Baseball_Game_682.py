class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        """
        We check if we find a number, just append to array, if you see C then remove the latest indserted element from the array. 
        If you see D then take the latest inserted element, double it and then add again.
        If you see + operation, take the previous two digits add them and append to an array.
        Finally, calcualte the total sum of all elements in the array.
        """

        record = []
        previous_item = None

        for op in operations:
            if op.lstrip("-").isdigit():
                record.append(int(op))
            elif op == "C":
                previous_item = record[::-1][0]
                record.remove(previous_item)
            elif op == "D":
                doubled_val = record[::-1][0] * 2
                record.append(doubled_val)
            elif op == "+":
                total_val = record[::-1][0] + record[::-1][1]
                record.append(total_val)

        total = 0
        for num in record:
            total += num

        return total
