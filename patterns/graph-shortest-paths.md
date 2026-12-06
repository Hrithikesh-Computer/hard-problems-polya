# Graph Shortest Paths

- **Recognise it when:** the goal is minimum accumulated cost between vertices and edges have weights or special structure.
- **Core idea:** BFS for equal edge costs; 0-1 BFS for weights in `{0,1}`; Dijkstra for nonnegative weights; Bellman-Ford when negative edges matter. Match algorithm assumptions to the input.
- **Template code:** choose algorithm based on edge weights; record parent/predecessor if a path is needed.
- **Problems that used it:**
- **Common pitfalls:** Dijkstra with negative edges; stale priority-queue entries; overflow in distance addition; disconnected vertices; directed vs undirected edges.
