from sorting_frames import trace, render
assert trace([3, 1, 2]) == [[3, 1, 2], [1, 3, 2], [1, 2, 3]]
assert 'Bubble sort' in render(trace([2, 1]))
print('Sort tests passed')
