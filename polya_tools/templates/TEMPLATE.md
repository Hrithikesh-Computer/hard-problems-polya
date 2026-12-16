---
platform: {{platform}}
source: {{source}}
difficulty: {{difficulty}}
tags: {{tags}}
constraints: {{constraints}}
hint_level: {{hint_level}}
review_date: {{review_date}}
verification_status: implemented-verification-pending
independent_resolve_date:
---

# <Problem title>

- Date started: | Date solved: | Independent re-solve date: | Total time:
- Verification: Implemented—verification pending until the one-week re-solve and tests pass.

## Introduction

Introduce the setting and motivation in a few plain-language sentences. State what is being asked and why it matters; do not describe the solution approach here.

## Use-Case Story

Describe a concrete person, system, or situation that needs this result. Explain what the inputs represent and how the output would be used; keep the story faithful to the problem rather than implying extra requirements.

## Problem Statement

- **Inputs / data:**
- **Required result / objective:**
- **Constraints / evaluation criteria:**

## 1. Understand

**Ask:**
- What is the unknown, and what quantity will count as the answer?
- What information is given, and which constraints may interact?
- Can the problem be restated in a simpler, equivalent form?
- What is one small example or boundary case?

**Do:**
- Separate known facts from assumptions.
- Draw or write the constraints and units clearly.

- **Unknown:**
- **Given / data:**
- **Condition / constraints (and what complexity they imply):**
- **In my own words:**
- **Small example worked by hand:**
- **Edge cases:**

## 2. Plan

**Ask:**
- Have I solved a related problem with a similar invariant or construction?
- What is the simplest special case, and what brute-force oracle can verify it?
- Which failed idea should be avoided, and why did it fail?

**Do:**
- State the key insight in one sentence.
- Separate input validation, core solving, brute-force checking, and metrics.

## 2b. Geometry / Physics Setup

Include this block for geometry and physics problems.

- **Coordinate system, units, sign conventions:**
- **Model and assumptions** (point mass? rigid? frictionless? 2D or 3D?):
- **Degenerate cases** (collinear, coincident points, zero-length, tangent):
- **Integer or floating point?** If integer, use exact predicates (cross product). If float, state `eps` and why:
- **Limiting / special cases with known answers** (Pólya's “simpler problem”):
- **Checks I will run:** dimensional analysis, conservation, symmetry, limiting cases, convergence, analytic or exact brute-force comparison.

## 3. Carry Out

**Ask:**
- Are the invariant and projection or construction maintained after every step?
- Which helper can be tested independently?
- Is the implementation returning or mutating the original input correctly?

**Do:**
- Test the smallest known example before the full implementation.
- Add edge-case tests and rerun the focused suite.

- **Algorithm steps:**
- **Why it is correct (invariant / proof sketch):**
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

**Ask:**
- Does the solution answer the original question rather than only a simpler case?
- Can brute force or an analytic check verify a small instance?
- What remains empirical, and what is proved?
- What assumption could fail outside the test examples?

**Do:**
- Run a small stress test and report the result.
- Compare time, space, alternatives, and false-confidence risks.

- **Stress test passed?** (N random cases)
- **Time / space complexity:**
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/`)
- **Re-solve dates:** +1 week / +1 month / +3 months
