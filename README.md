# Sorting Algorithm Visualizer

Sorting algorithms are useful to compare when both their result and intermediate work can be inspected. The demo verifies sorted output and reports the cost of a stable merge routine.

[![Tests](https://github.com/Ykpern/sorting-visualizer/actions/workflows/tests.yml/badge.svg)](https://github.com/Ykpern/sorting-visualizer/actions/workflows/tests.yml)

## Unsorted, sorted and duplicate-containing arrays

Three arrays are independently verified after sorting. The instrumented merge sort counts three comparisons and five moves for `[3,1,2]`; the already ordered array has a different comparison count.

| Measurement | Result | Report field |
| --- | --- | --- |
| Whether all core outputs match sorted references | `true` | `all_verified` |
| Merge-sort comparisons, moves and results | 3 items; first: `{"id": "a", "sorted": [1, 2, 3], "comparisons": 3, "moves": 5, "verified": true}` | `engineering_analysis.benchmarks` |

`arrays` contains IDs and ordered numeric values to sort.

Fixture: [`examples/scenario.json`](examples/scenario.json). Fields — `arrays`: array (3 items; object).

## Operation counts make a reproducible comparison

The core visualizer generates comparison frames for its implemented sorting process. The workflow verifies sorted values for several arrays. The independent merge sort recursively divides arrays, merges sorted halves, and counts element comparisons and moves including copied tails.

Count element comparisons and copied values rather than relying on unstable wall-clock timing for tiny arrays. Duplicate and ordered inputs test correctness in different branches of the merge.

### Recursive merge-sort comparison

The independent benchmark uses a stable merge routine and counts comparisons and element moves while reconstructing the sorted values.

```mermaid
flowchart TD
    A["Unsorted values"] --> B{"Length at most one?"}
    B -->|Yes| C["Return sequence"]
    B -->|No| D["Split sequence into two halves"]
    D --> E["Recursively sort left half"]
    D --> F["Recursively sort right half"]
    E --> G{"Both halves have remaining elements?"}
    F --> G
    G -->|Yes| H["Compare front elements"]
    H --> I{"Left element at most right?"}
    I -->|Yes| J["Append left and advance its index"]
    I -->|No| K["Append right and advance its index"]
    J --> G
    K --> G
    G -->|No| L["Append remaining tail and count moves"]
    L --> M["Return merged output"]
    C --> N["Verify against sorted reference"]
    M --> N
```

## Interpretation limits

Operation counts are not wall-clock benchmarks or memory limits, and the visualizer is educational.

## Repeat the experiment

**Runtime:** Python 3.12; no external Python packages required.

```sh
git clone https://github.com/Ykpern/sorting-visualizer.git
cd sorting-visualizer
python report_cli.py --input examples/scenario.json --output report.json
```

The report prints UTF-8 JSON; `--output` also saves it.

## Implementation entry points

| Module | Responsibility | Code entry points |
| --- | --- | --- |
| [`sorting_frames.py`](sorting_frames.py) | Generate sorting frames | `trace`, `render` |
| [`sort_comparison.py`](sort_comparison.py) | Sorted result and operation report (scenario orchestration) | `insertion`, `base_run`, `run` |
| [`algorithm_benchmark.py`](algorithm_benchmark.py) | Run instrumented merge sort | `merge_sort`, `analyze` |

## Follow-up experiment

Compare already sorted, reverse-sorted and repeated values; inspect how operation counts differ.

<details>
<summary>Run multiple inputs — optional local interfaces</summary>

[`server.py`](server.py) and [`dashboard/`](dashboard/) provide the local editor:

```sh
python server.py --port 8000
```

Open <http://127.0.0.1:8000>; edit, run and export JSON.

In another terminal, run the [client](client.py) or [batch runner](batch_runner.py):

```sh
python client.py --port 8000 --input examples/scenario.json --output report.json
python batch_runner.py examples/batch.json --workers 2
```

- Read: `GET /api/info`, `GET /api/scenario`
- Execute: `POST /api/run`, `POST /api/batch` (body: `{"items": [...], "workers": 2}`). POST request bodies are limited to 256 KiB, with a five-second socket read timeout.
- Batch: ID + scenario per entry; 16 items, 4 workers maximum. Ordered results, isolated failures, successful-input SHA-256 fingerprints.

Raw HTTP request in PowerShell:

```powershell
curl.exe -s -H "Content-Type: application/json" --data-binary "@examples/scenario.json" http://127.0.0.1:8000/api/run
```

These interfaces bind to loopback for local experimentation.

</details>

## Reproduce the checks

[`test_algorithm_benchmark.py`](test_algorithm_benchmark.py) checks the sample invariants, including:

```python
self.assertTrue(all((r['verified'] for r in report['benchmarks'])))
self.assertEqual(report['benchmarks'][0]['sorted'], [1, 2, 3])
```

Commands in [GitHub Actions](.github/workflows/tests.yml):

```sh
python test_sorting_frames.py
python test_sort_comparison.py
python test_server.py
python test_algorithm_benchmark.py
python test_client.py
python test_batch_runner.py
```
