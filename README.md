# Computational Argumentation: Companion Code

Runnable reference implementations and Answer Set Programming (`clingo`) encodings accompanying *Computational Argumentation* (*밑바닥부터 이해하는 계산 논증*).

- **Official Web Book (Korean)**: [밑바닥부터 이해하는 계산 논증](https://cigllab.dev/ko/books/computational-argumentation/) | [부록 B. 실습 코드](https://cigllab.dev/ko/books/computational-argumentation/appendix-code/) | [부록 C. 참고문헌](https://cigllab.dev/ko/books/computational-argumentation/references/)
- **WikiDocs Mirror (Korean)**: [wikidocs.net/book/22673](https://wikidocs.net/book/22673) | [부록. 실습 코드 안내](https://wikidocs.net/519992) | [참고문헌](https://wikidocs.net/519980)
- **Project Website**: [cigllab.dev](https://cigllab.dev)

## Files

| File | Related Chapters | Description |
| :--- | :--- | :--- |
| [`af_solver.py`](https://github.com/cigllab/computational-argumentation-code/blob/main/af_solver.py) | [Ch. 13](https://cigllab.dev/ko/books/computational-argumentation/ch13/) ([WikiDocs](https://wikidocs.net/519987)) | Pure Python 3 standard-library Dung Abstract Argumentation (`AF`) solver (exhaustive and backtracking search, `DC`/`DS` acceptance) |
| [`af_encoding.lp`](https://github.com/cigllab/computational-argumentation-code/blob/main/af_encoding.lp) | [Ch. 14](https://cigllab.dev/ko/books/computational-argumentation/ch14/) ([WikiDocs](https://wikidocs.net/519988)) | `clingo` ASP encoding of Dung `AF` semantics (complete, preferred, stable) with test instances |
| [`aba_aspic_examples.lp`](https://github.com/cigllab/computational-argumentation-code/blob/main/aba_aspic_examples.lp) | [Ch. 6](https://cigllab.dev/ko/books/computational-argumentation/ch06/), [Ch. 9](https://cigllab.dev/ko/books/computational-argumentation/ch09/), [Ch. 10](https://cigllab.dev/ko/books/computational-argumentation/ch10/) ([WikiDocs Ch. 6](https://wikidocs.net/519970), [9](https://wikidocs.net/519975), [10](https://wikidocs.net/519976)) | Minimal `ABA` and `ASPIC+` encodings based on library-loan and administrative-permit examples |

## Quick Start

### Python `AF` Solver (Python 3.8+, no external dependencies)

```bash
python3 af_solver.py
```

### `clingo` ASP Encodings

```bash
# Complete extensions (default)
clingo 0 af_encoding.lp

# Stable extensions
clingo 0 af_encoding.lp -c sem=stable

# Preferred extensions (subset-maximal complete)
clingo 0 af_encoding.lp -c sem=preferred --enum-mode=domRec --heuristic=Domain

# ABA / ASPIC+ minimal examples
clingo 0 aba_aspic_examples.lp
```

## License

MIT
