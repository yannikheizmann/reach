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


def outline(e):
    """The element's point list, shapes as their closed outline."""
    t = e.get("type")
    if t == "rectangle":
        x, y = e.get("x", 0), e.get("y", 0)
        w, h = e.get("width", 0), e.get("height", 0)
        return [[x, y], [x + w, y], [x + w, y + h], [x, y + h],
                [x, y]]
    if t == "diamond":
        x, y = e.get("x", 0), e.get("y", 0)
        w, h = e.get("width", 0), e.get("height", 0)
        return [[x + w / 2, y], [x + w, y + h / 2],
                [x + w / 2, y + h], [x, y + h / 2],
                [x + w / 2, y]]
    if t == "ellipse":
        x, y = e.get("x", 0), e.get("y", 0)
        rx, ry = e.get("width", 0) / 2, e.get("height", 0) / 2
        cx, cy = x + rx, y + ry
        return [[cx + rx * math.cos(2 * math.pi * i / 48),
                 cy + ry * math.sin(2 * math.pi * i / 48)]
                for i in range(49)]
    x, y = float(e.get("x") or 0), float(e.get("y") or 0)
    return [[px + x, py + y] for px, py in e.get("points") or []]


def bounds_of(points):
    """(x, y, width, height) of a point list."""
    xs = [float(p[0]) for p in points or []]
    ys = [float(p[1]) for p in points or []]
    if not xs:
        return 0.0, 0.0, 0.0, 0.0
    x, y = min(xs), min(ys)
    return x, y, max(xs) - x, max(ys) - y
