# Segment Tree and Fenwick Tree (BIT)

- **Recognise it when:** point updates and range aggregates, or prefix-frequency queries, are interleaved.
- **Core idea:** Fenwick trees support prefix aggregates and point updates in `O(log n)`; segment trees support associative range queries and flexible updates in `O(log n)`.
- **Template code:** add the chosen structure after stating the identity element and merge operation.
- **Problems that used it:**
- **Common pitfalls:** 0-based/1-based index conversion; Fenwick lowbit loop; segment-tree interval convention; lazy propagation needed for range updates; coordinate compression must preserve order.
