# RubricSignal

Measure agreement between two graders with Cohen’s kappa and a disagreement log.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Use pairs of categorical scores. Kappa is null if expected agreement is one.

## Example input

```json
{
  "ratings": [
    [
      "A",
      "A"
    ],
    [
      "B",
      "A"
    ],
    [
      "B",
      "B"
    ],
    [
      "A",
      "B"
    ]
  ]
}
```

## Example result

```json
{
  "agreement": 0.5,
  "expected": 0.5,
  "disagreements": [
    1,
    3
  ],
  "kappa": 0.0
}
```

## Reference check

The built-in test evaluates `output["kappa"] == 0 and output["disagreements"] == [1,3]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
