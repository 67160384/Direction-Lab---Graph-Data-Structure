import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

class graph_structure:
    def __init__(self):
        self.graph = {} 

    def add_edge(self, node, neighbor):
        """เพิ่มเส้นเชื่อมแบบไม่กำกับทิศ (undirected)"""
        if node not in self.graph:
            self.graph[node] = []
        if neighbor not in self.graph:
            self.graph[neighbor] = []
        if neighbor not in self.graph[node]:
            self.graph[node].append(neighbor)
        if node not in self.graph[neighbor]:
            self.graph[neighbor].append(node)

    def show_graph(self):
        print("=== adjacency list ===")
        for node, neighbors in self.graph.items():
            print(f"{node} -> {neighbors}")

    def plot_graph(self, title="Graph Structure", highlight_nodes=None):
        G = nx.Graph(self.graph)
        pos = nx.spring_layout(G, seed=42)
        plt.figure(figsize=(6, 4))

        node_colors = []
        for n in G.nodes():
            if highlight_nodes and n in highlight_nodes:
                node_colors.append("lightcoral")
            else:
                node_colors.append("skyblue")

        nx.draw(
            G, pos,
            with_labels=True,
            node_color=node_colors,
            node_size=1200,
            font_size=12,
            font_weight='bold',
            edge_color='gray'
        )
        plt.title(title)
        plt.show()

    # ---------------- BFS & DFS ----------------
    def bfs(self, start):
        """Breadth-First Search: คืนลำดับการเยี่ยมชมเป็น list"""
        if start not in self.graph:
            return []
        visited = set([start])
        order = []
        q = deque([start])

        while q:
            u = q.popleft()
            order.append(u)
            for v in sorted(self.graph[u]):  # เรียงเพื่อผลลัพธ์คงที่
                if v not in visited:
                    visited.add(v)
                    q.append(v)
        return order

    def dfs(self, start):
        """Depth-First Search (iterative): คืนลำดับการเยี่ยมชมเป็น list"""
        if start not in self.graph:
            return []
        visited = set()
        order = []
        stack = [start]

        while stack:
            u = stack.pop()
            if u in visited:
                continue
            visited.add(u)
            order.append(u)
            # ใส่ reverse เพื่อให้ pop แล้วได้เรียงจากตัวอักษรเล็ก -> ใหญ่
            for v in sorted(self.graph[u], reverse=True):
                if v not in visited:
                    stack.append(v)
        return order


if __name__ == "__main__":
    g = graph_structure()

    # ตัวอย่างกราฟ
    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('C', 'D')
    g.add_edge('D', 'E')

    g.show_graph()

    bfs_order = g.bfs('A')
    dfs_order = g.dfs('A')

    print("BFS from A :", bfs_order)
    print("DFS from A :", dfs_order)

    # กราฟที่ 1 : ไฮไลต์ลำดับ BFS
    g.plot_graph(
        title="Graph Structure (BFS order)",
        highlight_nodes=bfs_order
    )

    # กราฟที่ 2 : ไฮไลต์ลำดับ DFS
    g.plot_graph(
        title="Graph Structure (DFS order)",
        highlight_nodes=dfs_order
    )
