# Union-Find (Disjoint Set Union)

- **Recognise it when:** components are merged repeatedly and connectivity/component size is queried.
- **Core idea:** parent pointers with path compression and union by size/rank give near-constant amortized operations. Maintain component metadata at roots only.
- **Template code:**
  ```python
  def find(x):
      if parent[x] != x:
          parent[x] = find(parent[x])
      return parent[x]
  ```
- **Problems that used it:**
- **Common pitfalls:** updating metadata on a non-root; counting successful vs attempted unions; rollback or deletions are not supported by ordinary DSU.
