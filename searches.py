from queue import Queue, PriorityQueue
import node
import time

class Search:
    def __init__(self, puzzle):
        # Arama işlemleri için başlangıç düğümü oluşturulur
        self.start = node.Node(puzzle)

    def bestFirst(self):
        # Breadth-First Search (BFS) algoritması - Enhanced version
        start_time = time.perf_counter()
        
        closed = set()  # Ziyaret edilen durumlar - Set kullanarak O(1) lookup
        leaves = Queue()  # Genişletilecek düğümler
        leaves.put(self.start)
        
        # Performance metrics
        nodes_expanded = 0
        nodes_enqueued = 1  # Start node is already enqueued
        max_frontier_size = 1

        while True:
            if leaves.empty():
                end_time = time.perf_counter()
                return {
                    'result': None,
                    'nodes_expanded': nodes_expanded,
                    'nodes_enqueued': nodes_enqueued,
                    'max_frontier_size': max_frontier_size,
                    'execution_time': end_time - start_time
                }

            actual = leaves.get()
            state_key = tuple(item for row in actual.state.puzzle for item in row)
            
            if actual.goalState():
                end_time = time.perf_counter()
                return {
                    'result': actual,
                    'nodes_expanded': nodes_expanded,
                    'nodes_enqueued': nodes_enqueued,
                    'max_frontier_size': max_frontier_size,
                    'execution_time': end_time - start_time
                }

            elif state_key not in closed:
                closed.add(state_key)
                nodes_expanded += 1
                
                succ = actual.succ()
                while not succ.empty():
                    child = succ.get()
                    child_state_key = tuple(item for row in child.state.puzzle for item in row)
                    if child_state_key not in closed:
                        leaves.put(child)
                        nodes_enqueued += 1
                
                # Update max frontier size
                current_frontier_size = leaves.qsize()
                if current_frontier_size > max_frontier_size:
                    max_frontier_size = current_frontier_size

    def aSearch(self, heuristic):
        # A* algoritması: f(n) = g(n) + h(n) - Enhanced version
        start_time = time.perf_counter()
        
        leaves = PriorityQueue()
        start_heur = self.start.costHeur(heuristic)
        leaves.put((start_heur + self.start.depth, start_heur, len(self.start.moves), self.start))
        closed = set()
        
        # Performance metrics
        nodes_expanded = 0
        nodes_enqueued = 1  # Start node is already enqueued
        max_frontier_size = 1

        while not leaves.empty():
            _, _, _, actual = leaves.get()
            state_key = tuple(item for row in actual.state.puzzle for item in row)

            if actual.goalState():
                end_time = time.perf_counter()
                return {
                    'result': actual,
                    'nodes_expanded': nodes_expanded,
                    'nodes_enqueued': nodes_enqueued,
                    'max_frontier_size': max_frontier_size,
                    'execution_time': end_time - start_time
                }

            if state_key not in closed:
                closed.add(state_key)
                nodes_expanded += 1
                
                succ = actual.succ()
                while not succ.empty():
                    child = succ.get()
                    child_state_key = tuple(item for row in child.state.puzzle for item in row)
                    if child_state_key not in closed:
                        h = child.costHeur(heuristic)
                        f = h + child.depth
                        leaves.put((f, h, len(child.moves), child))
                        nodes_enqueued += 1
                
                # Update max frontier size
                current_frontier_size = leaves.qsize()
                if current_frontier_size > max_frontier_size:
                    max_frontier_size = current_frontier_size