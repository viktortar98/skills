# Weighing software changes

What agents comparing code changes and refactorings get wrong:

- **Unbundle scope before ruling out an option.** Do not hide a targeted adoption (such as a library or new data model in one hotspot) inside an all-or-nothing codebase rewrite. Put the scoped option on the frontier beside the small fix and the full rewrite.
- **Measure actual blast radius instead of file count.** Count real call sites and changed lines before calling an option expensive. Touching ten thin callers can be smaller and safer than changing one entangled file.
- **Separate mechanical lines from entangled lines.** Raw line count treats unequal costs as equal. Separate:
  - **Mechanical lines** (tests, type declarations, compiler-checked wiring, and local changes whose correctness the build or linter verifies). They are cheap to write, safe to delegate to a cheaper model tier, and cheap to maintain.
  - **Entangled lines** (non-local runtime invariants, hidden ordering or timing dependencies, shared mutable state, and contracts that only manual reading or runtime tests verify). They are expensive to edit, prone to regressions, and costly to maintain.
- **Weigh upfront work by how often an area changes and compounding return.** Check git change frequency and defect history for the area. In areas that change often, spending mechanical lines to replace entangled runtime invariants with compiler-checked types compounds because it lowers the defect rate and the model tier needed for future edits. In stable areas, that upfront work rarely pays back.
