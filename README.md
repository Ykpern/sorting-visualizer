# Sorting Algorithm Visualizer

[![Tests](https://github.com/Ykpern/sorting-visualizer/actions/workflows/tests.yml/badge.svg)](https://github.com/Ykpern/sorting-visualizer/actions/workflows/tests.yml)

Sorting algorithms are useful to compare when both their result and intermediate work can be inspected. The demo verifies sorted output and reports the cost of a stable merge routine.

## How it works

The core visualizer generates comparison frames for its implemented sorting process. The workflow verifies sorted values for several arrays. The independent merge sort recursively divides arrays, merges sorted halves, and counts element comparisons and moves including copied tails.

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

## Getting started

**Requirements:** Python 3.12 (CI version). The repository has no third-party package installation step.

```sh
git clone https://github.com/Ykpern/sorting-visualizer.git
cd sorting-visualizer
```

Run the complete example without starting a server:

```sh
python report_cli.py --input examples/scenario.json --output report.json
```

For the interactive workbench, start the local service:

```sh
python server.py --port 8000
```

Visit <http://127.0.0.1:8000>. The page loads a sample scenario, lets you edit its JSON, sends it to the local workflow and displays the returned report. Use the export feature to save a JSON result.

## Input and sample results

`arrays` contains IDs and ordered numeric values to sort.

| Field | Shape in the fixture |
| --- | --- |
| `arrays` | array (3 items; object) |

The shipped input in `examples/scenario.json` is reproduced below.

```json
{
  "arrays": [
    {
      "id": "a",
      "values": [
        3,
        1,
        2
      ]
    },
    {
      "id": "b",
      "values": [
        1,
        2,
        3
      ]
    },
    {
      "id": "c",
      "values": [
        2,
        2,
        1
      ]
    }
  ]
}
```

### What to look for in the report

The values below come from an actual local run of the shipped fixture. Arrays and long objects are summarized where necessary; the full command output contains every field. Timings, random IDs or platform-dependent measurements can vary.

| Result field | Meaning | Sample result |
| --- | --- | --- |
| `all_verified` | Whether all core outputs match sorted references | `true` |
| `engineering_analysis.benchmarks` | Merge-sort comparisons, moves and results | 3 items; first: `{"id": "a", "sorted": [1, 2, 3], "comparisons": 3, "moves": 5, "verified": true}` |

The `engineering_analysis` section comes from `algorithm_benchmark.py`. It uses the assumptions described in the implementation notes above.

### Experiment

Compare already sorted, reverse-sorted and repeated values; inspect how operation counts differ.

## Repository map

| File or directory | Responsibility |
| --- | --- |
| [`sorting_frames.py`](sorting_frames.py) | Generate sorting frames. |
| [`sort_comparison.py`](sort_comparison.py) | Parse the current scenario and assemble the primary and independent reports. |
| [`algorithm_benchmark.py`](algorithm_benchmark.py) | Run instrumented merge sort. |
| [`examples/scenario.json`](examples/scenario.json) | Reproducible input used by the report and tests. |
| `report_cli.py` | Offline JSON entry point, validation and optional atomic report output. |
| `server.py` | Loopback HTTP API and static workbench assets. |
| `client.py` | Local HTTP client with JSON responses and structured errors. |
| `batch_runner.py` / `examples/batch.json` | Bounded concurrent execution and its runnable input. |
| `dashboard/` | HTML, CSS and JavaScript for the scenario editor and report view. |
| `test_*` | Standalone core tests plus scenario, analysis and integration verification. |
| `.github/workflows/tests.yml` | CI commands for the repository. |

## Local API and batch execution

The service listens on loopback; it is for development rather than public deployment. While the server is running, the Python client can execute the same scenario through HTTP:

```sh
python client.py --port 8000 --input examples/scenario.json --output report.json
```

| Method | Endpoint | Behavior |
| --- | --- | --- |
| `GET` | `/api/info` | Project title and request-size metadata. |
| `GET` | `/api/scenario` | Complete sample scenario. |
| `POST` | `/api/run` | Accept one JSON scenario and return its report. |
| `POST` | `/api/batch` | Accept `{ "items": [...], "workers": 2 }` and return ordered per-scenario results. |

Example of an equivalent request in PowerShell (with the server running):

```powershell
curl.exe -s -H "Content-Type: application/json" --data-binary "@examples/scenario.json" http://127.0.0.1:8000/api/run
```

Run several scenarios locally without HTTP:

```sh
python batch_runner.py examples/batch.json --workers 2
```

Each batch entry includes a unique ID and a scenario object. The batch runner accepts up to sixteen scenarios and four workers, preserves input order, isolates invalid entries and includes a SHA-256 fingerprint of each successful input. No report is written unless an output path is explicitly requested.

## Tests

The scenario and `algorithm_benchmark.py` tests check sample-specific behavior, the merged report and preservation of the input. Server and client tests make real loopback HTTP requests; the batch tests cover bounded execution, order and failure isolation.

A regression check from [`test_algorithm_benchmark.py`](test_algorithm_benchmark.py) pins the following sample expectations (excerpt):

```python
self.assertTrue(all((r['verified'] for r in report['benchmarks'])))
self.assertEqual(report['benchmarks'][0]['sorted'], [1, 2, 3])
```

Run the same standalone test scripts configured in GitHub Actions:

```sh
python test_sorting_frames.py
python test_sort_comparison.py
python test_server.py
python test_algorithm_benchmark.py
python test_client.py
python test_batch_runner.py
```

## Scope and trade-offs

Operation counts are not wall-clock benchmarks or memory limits, and the visualizer is educational.
