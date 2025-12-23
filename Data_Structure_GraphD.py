class GraphD:
    def __init__(self, n):
        self.M = [[0] * n for _ in range(n)]  # Initialize an n x n adjacency matrix

    def insertEdge(self, s, t):
        """Add a directed edge from vertex s to vertex t."""
        if s < len(self.M) and t < len(self.M):
            self.M[s][t] = 1  # Create an edge with direction from s to t

    def delEdge(self, s, t):
        """Delete a directed edge from vertex s to vertex t."""
        if s < len(self.M) and t < len(self.M):
            self.M[s][t] = 0  # Remove the directed edge from s to t

    def display(self):
        """Display the adjacency matrix of the graph."""
        for row in self.M:
            print(row)

if __name__ == "__main__":
    g = GraphD(5)
    g.insertEdge(0, 1)
    g.insertEdge(0, 4)
    g.insertEdge(1, 3)
    g.insertEdge(3, 4)

    print("Directed Graph adjacency matrix:")
    g.display()

    g.delEdge(0, 4)
    print("Directed Graph adjacency matrix after deleting edge (0, 4):")
    g.display()
