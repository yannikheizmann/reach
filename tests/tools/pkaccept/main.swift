// PencilKit acceptance harness.
//
// Asks Apple's own PencilKit framework to reconstruct a drawing from the
// bytes reach wrote, then prints what Apple sees. A LOAD_OK with matching
// geometry is owner-framework acceptance.
//
// Build:  swiftc -O main.swift -o pkaccept
// Run:    ./pkaccept drawing.pkdrawing

import Foundation
import PencilKit
import AppKit

guard CommandLine.arguments.count >= 2 else {
    FileHandle.standardError.write("usage: pkaccept <file>\n".data(using: .utf8)!)
    exit(2)
}
let url = URL(fileURLWithPath: CommandLine.arguments[1])
let data: Data
do {
    data = try Data(contentsOf: url)
} catch {
    print("READ_ERROR \(error)")
    exit(1)
}

func f(_ v: CGFloat) -> String { String(format: "%.4f", Double(v)) }
func rgb(_ c: NSColor) -> String {
    let s = c.usingColorSpace(.sRGB) ?? c
    return String(format: "#%02x%02x%02x/%.3f",
                  Int((s.redComponent * 255).rounded()),
                  Int((s.greenComponent * 255).rounded()),
                  Int((s.blueComponent * 255).rounded()),
                  Double(s.alphaComponent))
}

do {
    let drawing = try PKDrawing(data: data)
    print("LOAD_OK strokes=\(drawing.strokes.count)")
    print("BOUNDS \(f(drawing.bounds.origin.x)) \(f(drawing.bounds.origin.y)) \(f(drawing.bounds.size.width)) \(f(drawing.bounds.size.height))")
    for (si, stroke) in drawing.strokes.enumerated() {
        let ink = stroke.ink
        print("STROKE \(si) ink=\(ink.inkType.rawValue) color=\(rgb(ink.color)) transform=\(stroke.transform)")
        if let mask = stroke.mask {
            print("  MASK bounds=\(mask.bounds)")
        }
        var parts: [String] = []
        for p in stroke.path {
            parts.append("(\(f(p.location.x)),\(f(p.location.y))"
                         + "|sz=\(f(p.size.width))x\(f(p.size.height))"
                         + "|op=\(f(p.opacity))"
                         + "|f=\(f(p.force))"
                         + "|az=\(f(p.azimuth))"
                         + "|alt=\(f(p.altitude))"
                         + "|t=\(f(p.timeOffset)))")
        }
        print("  POINTS n=\(stroke.path.count) " + parts.joined(separator: " "))
    }
} catch {
    print("LOAD_ERROR \(type(of: error)) \(error)")
    exit(1)
}
