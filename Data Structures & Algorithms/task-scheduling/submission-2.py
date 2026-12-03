class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count = Counter(tasks)

        # Dont need to keep track of task letter
        # Each 'count' value represents a unique task
        task_heap = [-freq for freq in count.values()]
        heapq.heapify(task_heap)

        q = deque()
        steps = 0

        while task_heap or q:
            steps += 1

            if task_heap:
                freq = 1 + heapq.heappop(task_heap)
                if freq:
                    q.append((freq, steps + n))
            else:
                steps = q[0][1]

            if q and q[0][1] == steps:
                heapq.heappush(task_heap, q.popleft()[0])

        return steps
                


