# Graph Message Passing

- **Recognise it when:** node features and labels are accompanied by adjacency, edge lists, or graph sets.
- **Core idea:** aggregate neighbor representations with permutation-invariant operations, then update the local representation repeatedly.
- **Template code:** neighbor aggregate -> sum/mean/max combine -> residual nonlinear update -> graph readout.
- **Problems that used it:** GNN message-passing mini-project.
- **Common pitfalls:** node-order dependence, not handling isolated nodes, over-smoothing, and flattening graph sets into an arbitrary ordering.
