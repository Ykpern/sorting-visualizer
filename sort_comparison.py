"""Compare bubble-sort and insertion-sort traces on multiple arrays, count operations and verify sorted output for each algorithm."""
from sorting_frames import trace

def insertion(values):
    a = list(values)
    frames = [a.copy()]
    comparisons = 0
    moves = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] <= key:
                break
            a[j + 1] = a[j]
            j -= 1
            moves += 1
        a[j + 1] = key
        frames.append(a.copy())
    return (frames, comparisons, moves)

def base_run(data):
    rows = []
    for case in data['arrays']:
        values = case['values']
        bubble = trace(values)
        ins, comparisons, moves = insertion(values)
        rows.append({'id': case['id'], 'sorted': bubble[-1], 'bubble_swaps': len(bubble) - 1, 'insertion_comparisons': comparisons, 'insertion_moves': moves, 'verified': bubble[-1] == ins[-1] == sorted(values), 'bubble_frames': bubble, 'insertion_frames': ins})
    return {'cases': rows, 'all_verified': all((r['verified'] for r in rows))}


from algorithm_benchmark import analyze as engineering_analysis

def run(data):
    """Execute core and independent engineering analyses on a shared scenario."""
    report = base_run(data)
    return {**report, "engineering_analysis": engineering_analysis(data)}
