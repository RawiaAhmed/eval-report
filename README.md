# eval-report

A small Python CLI that summarises an evaluation run from
[postmatch](https://github.com/RawiaAhmed/postmatch): accuracy per field,
weakest first, and every failed check with what was expected and what the
model returned.

Standard library only, no dependencies.

## Run

```bash
python3 eval_report.py                 # uses the bundled sample_results.json
python3 eval_report.py path/to/latest.json
```

## Test

```bash
python3 -m unittest
```
