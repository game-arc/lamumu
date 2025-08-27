from collections import deque

class PathFinding:
    def __init__(self, game):
        self.game = game
        self.map = game.map.mini_map
        self.ways = [(-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (1, -1), (1, 1), (-1, 1)]
        self.graph = {}
        self.get_graph()

    def get_path(self, start, goal):
        self.visited = self.bfs(start, goal, self.graph)
        path = [goal]
        step = self.visited.get(goal, start)

        while step and step != start:
            path.append(step)
            step = self.visited[step]
        return path[-1]

    def bfs(self, start, goal, graph):
        queue = deque([start])
        visited = {start: None}

        while queue:
            cur_node = queue.popleft()
            if cur_node == goal:
                break
            # safer access with get()
            next_nodes = graph.get(cur_node, [])

            for next_node in next_nodes:
                if next_node not in visited and next_node not in self.game.object_handler.npc_positions:
                    queue.append(next_node)
                    visited[next_node] = cur_node
        return visited

    def get_graph(self):
        self.graph = {}
        walkable_nodes = []
        for y, row in enumerate(self.map):
            for x, col in enumerate(row):
                if not col:
                    walkable_nodes.append((x, y))
        for node in walkable_nodes:
            x, y = node
            neighbors = []
            for dx, dy in self.ways:
                nx, ny = x + dx, y + dy
                if (nx, ny) in walkable_nodes:
                    neighbors.append((nx, ny))
            self.graph[node] = neighbors
