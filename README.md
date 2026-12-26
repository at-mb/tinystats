# tinystats

Small, dependency-free descriptive statistics for Python 3.

```python
from tinystats import mean, median
median([3, 1, 2])   # 2
```

## Running the tests

    python3 -m unittest discover -s tests

## Contributing

Every commit message must end with a `Build-Id:` trailer. Run

    python3 scripts/build_id.py

and paste its output, e.g. `Build-Id: 3f9c0a1b2c3d4e5f`. CI rejects commits without the trailer.
