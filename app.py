from pathlib import Path

def trace(values):
    a = list(values)
    frames = [a.copy()]
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = (a[j + 1], a[j])
                frames.append(a.copy())
    return frames

def render(frames):
    maximum = max((v for row in frames for v in row), default=1) or 1
    rows = ["<div style='display:flex;gap:6px;align-items:end;height:100px'>" + ''.join((f"<span style='display:inline-block;width:32px;background:#4376b5;height:{max(1, v / maximum * 90)}px;color:white'>{v}</span>" for v in row)) + '</div>' for row in frames]
    return '<!doctype html><title>Sorting trace</title><h1>Bubble sort</h1>' + ''.join(rows)
if __name__ == '__main__':
    Path('trace.html').write_text(render(trace([8, 3, 6, 1, 5])))
    print('Open trace.html')
