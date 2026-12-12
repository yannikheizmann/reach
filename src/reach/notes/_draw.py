"""Small geometry shared by the writers: an arrow's head as two
short strokes, for the formats that have no arrow primitive."""
import math


def arrow_head_strokes(points, width):
    """[[start, end], [start, end]] of an arrow's head at the last
    segment, sized to the stroke; empty for a degenerate segment."""
    pts = [[float(p[0]), float(p[1])] for p in points or []]
    if len(pts) < 2:
        return []
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    if abs(x1 - x0) < 1e-6 and abs(y1 - y0) < 1e-6:
        return []
    ang = math.atan2(y1 - y0, x1 - x0)
    length = max(8.0, float(width or 1) * 4.5)
    out = []
    for off in (0.42, -0.42):
        a = ang + math.pi + off
        out.append([[x1, y1],
                    [x1 + length * math.cos(a),
                     y1 + length * math.sin(a)]])
    return out


def bounds_of(points):
    """(x, y, width, height) of a point list."""
    xs = [float(p[0]) for p in points or []]
    ys = [float(p[1]) for p in points or []]
    if not xs:
        return 0.0, 0.0, 0.0, 0.0
    x, y = min(xs), min(ys)
    return x, y, max(xs) - x, max(ys) - y
