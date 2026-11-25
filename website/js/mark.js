(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.ReachMark = factory();
})(typeof self !== "undefined" ? self : this, function () {
  const ARM_COUNT = 16;

  // Measured on the source poster, as fractions of an arm's length: sixteen arms, long and short alternating.
  // `slope` is the wedge's half-width per unit length, `flare` where it starts to widen, `radius` the bulb,
  // `join` the angle (from the tip) at which the flare meets the bulb, and the two handles shape the flare.
  const TRACED = { short: 0.4366, slope: 0.06517, flare: 0.4231, radius: 0.13965, join: 115.5, handleIn: 0.1177, handleOut: 0.1421 };

  // Departures from the poster, where every long arm is equally long and every bulb ends in a half circle.
  const STRETCH = 1.18; // left and right arms, and the short arms beside them, relative to top and bottom
  const DIAGONAL = 0.82; // the four diagonal long arms relative to top and bottom
  const CAP = 0.62; // depth of the bulb's outer half; 1 is the poster's half circle
  const SQUARE = 0.62; // corner tightness of that outer half; 0.5523 is a true ellipse

  const VARIANTS = {
    full: TRACED,
    // Thicker wedges and bulbs so the mark stays legible at favicon and navigation sizes.
    small: { ...TRACED, short: 0.47, slope: 0.088, flare: 0.36, radius: 0.165 },
  };

  // One half turn of arms, clockwise from the top; the other half repeats it.
  const LENGTHS = [
    () => 1,
    (shape) => shape.short,
    () => DIAGONAL,
    (shape) => shape.short * STRETCH,
    () => STRETCH,
    (shape) => shape.short * STRETCH,
    () => DIAGONAL,
    (shape) => shape.short,
  ];

  const round = (n) => +n.toFixed(2);

  function armPath(length, shape) {
    const { slope, flare, radius, join, handleIn, handleOut } = shape;
    const phi = (join * Math.PI) / 180;
    const centre = 1 - radius * CAP;
    const along = Math.hypot(1, slope);
    const start = [flare, slope * flare];
    const startHandle = [flare + handleIn / along, slope * flare + (handleIn * slope) / along];
    const meet = [centre + radius * Math.cos(phi), radius * Math.sin(phi)];
    const meetHandle = [meet[0] - handleOut * Math.sin(phi), meet[1] + handleOut * Math.cos(phi)];
    const widest = [centre, radius];
    const capHandle = [centre + radius * CAP * SQUARE, radius];
    const tipHandle = [1, radius * SQUARE];
    const r = round(radius * length);
    const at = ([x, y], side = 1) => `${round(x * length)} ${round(y * length * side)}`;
    return (
      `M0 0L${at(start)}C${at(startHandle)} ${at(meetHandle)} ${at(meet)}A${r} ${r} 0 0 0 ${at(widest)}` +
      `C${at(capHandle)} ${at(tipHandle)} ${at([1, 0])}C${at(tipHandle, -1)} ${at(capHandle, -1)} ${at(widest, -1)}` +
      `A${r} ${r} 0 0 0 ${at(meet, -1)}C${at(meetHandle, -1)} ${at(startHandle, -1)} ${at(start, -1)}Z`
    );
  }

  function rays(variant = "full", scale = 100) {
    const shape = VARIANTS[variant];
    return Array.from({ length: ARM_COUNT }, (_, index) => {
      const angle = -90 + (index * 360) / ARM_COUNT;
      const length = scale * LENGTHS[index % 8](shape);
      return { angle, length, bulb: length * shape.radius, d: armPath(length, shape) };
    });
  }

  function viewBox(variant = "full", scale = 100, pad = 2) {
    let x = 0;
    let y = 0;
    for (const ray of rays(variant, scale)) {
      const a = (ray.angle * Math.PI) / 180;
      x = Math.max(x, Math.abs(Math.cos(a)) * ray.length + Math.abs(Math.sin(a)) * ray.bulb);
      y = Math.max(y, Math.abs(Math.sin(a)) * ray.length + Math.abs(Math.cos(a)) * ray.bulb);
    }
    const w = Math.ceil(x + pad);
    const h = Math.ceil(y + pad);
    return `${-w} ${-h} ${2 * w} ${2 * h}`;
  }

  function markup(variant = "full", scale = 100) {
    return rays(variant, scale)
      .map((ray) => `<path transform="rotate(${round(ray.angle)})" d="${ray.d}"/>`)
      .join("");
  }

  return { rays, viewBox, markup };
});
