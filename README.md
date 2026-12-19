# Computational Argumentation — Companion Code

Runnable reference implementations and Answer Set Programming (`clingo`) encodings accompanying *Computational Argumentation*.

## Files

| File | Related Chapters | Description |
| :--- | :--- | :--- |
| `af_solver.py` | Ch. 13 | Pure Python 3 standard-library Dung Abstract Argumentation (`AF`) solver (exhaustive and backtracking search, `DC`/`DS` acceptance) |
| `af_encoding.lp` | Ch. 14 | `clingo` ASP encoding of Dung `AF` semantics (grounded, complete, preferred, stable) with test instances |
| `aba_aspic_examples.lp` | Ch. 6, 9, 10 | Minimal `ABA` and `ASPIC+` encodings based on library-loan and administrative-permit examples |

## Quick Start

### Python `AF` Solver (Python 3.8+, no external dependencies)

```bash
python3 af_solver.py
```

### `clingo` ASP Encodings

```bash
# Stable extensions
clingo 0 af_encoding.lp

# Complete extensions
clingo 0 af_encoding.lp -c sem=complete

# Preferred extensions (subset-maximal complete)
clingo 0 af_encoding.lp -c sem=preferred --enum-mode=domRec --heuristic=Domain

# ABA / ASPIC+ minimal examples
clingo 0 aba_aspic_examples.lp
```

## License

MIT
