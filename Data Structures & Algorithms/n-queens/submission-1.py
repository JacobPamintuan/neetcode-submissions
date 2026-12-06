from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        if n == 0:
            return [[]]

        domains = [set(range(n)) for _ in range(n)]

        # Search the left half of the first row, including the center.
        domains[0] = set(range((n + 1) // 2))

        unassigned = set(range(n))
        placement = [-1] * n
        row_strings = ["." * c + "Q" + "." * (n - c - 1) for c in range(n)]
        results = []

        def fc_check(row, col, changes):
            for other_row in unassigned:
                distance = abs(other_row - row)
                domain = domains[other_row]

                # Same column, left diagonal, right diagonal.
                removed = domain.intersection((col, col - distance, col + distance))
                if removed:
                    domain.difference_update(removed)
                    changes.append((other_row, removed))

                    if not domain:
                        return False

            return True

        def backtrack():
            if not unassigned:
                results.append([row_strings[c] for c in placement])

                # Reflect solutions whose first queen is left of center.
                if placement[0] < n // 2:
                    results.append([row_strings[n - 1 - c] for c in placement])
                return

            row = min(unassigned, key=lambda r: len(domains[r]))
            unassigned.remove(row)

            for col in domains[row]:
                changes = []

                if fc_check(row, col, changes):
                    placement[row] = col
                    backtrack()
                    placement[row] = -1

                # Undo every removal, even if fc_check returned early.
                for other_row, removed in changes:
                    domains[other_row].update(removed)

            unassigned.add(row)

        backtrack()
        return results