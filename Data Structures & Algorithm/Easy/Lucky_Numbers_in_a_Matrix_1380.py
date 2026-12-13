class Solution(object):

  def luckyNumbers(self, matrix):
    """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """

    rows = len(matrix)
    cols = len(matrix[0])
    lucky_numbers = []

    for row in range(rows):
      row_min = min(matrix[row])
      for col in range(cols):
        col_max = max(matrix[r][col] for r in range(rows))
        if matrix[row][col] == col_max and matrix[row][col] == row_min:
          lucky_numbers.append(matrix[row][col])

    return lucky_numbers
