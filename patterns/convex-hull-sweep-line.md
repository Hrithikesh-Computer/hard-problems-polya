# Convex Hull and Sweep Line

- **Recognise it when:** an outer boundary, extreme points, geometric events ordered by one coordinate, or interval overlap is central.
- **Core idea:** monotone-chain hull sorts points and removes turns that violate the desired convexity rule. Sweep line sorts events, updates an active set, and maintains the invariant for the current coordinate.
- **Template code:** implement orientation as an exact cross product; define event ordering and tie-breaking explicitly.
- **Problems that used it:**
- **Common pitfalls:** whether collinear boundary points are retained; duplicate points; event tie order; active-set comparator changing with sweep position; degeneracies at shared endpoints.
