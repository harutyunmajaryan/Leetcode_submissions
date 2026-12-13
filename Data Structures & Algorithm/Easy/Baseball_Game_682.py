class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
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
