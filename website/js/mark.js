(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.ReachMark = factory();
})(typeof self !== "undefined" ? self : this, function () {
  // Ray lengths are fractions of the longest ray; `between` lists the rays from one cardinal ray to the next.
  const VARIANTS = {
    full: { vertical: 1, horizontal: 0.82, between: [0.5, 0.34, 0.64, 0.34, 0.5], halfAngle: 3.2, bulb: 0.145, taper: 0.035 },
    // Fewer, sturdier rays so the mark stays legible at favicon and navigation sizes.
    small: { vertical: 1, horizontal: 0.82, between: [0.38, 0.6, 0.38], halfAngle: 4.6, bulb: 0.15, taper: 0.02 },
  };
  const FLARE = 3.4;
  const NECK = 1.9;

  const round = (n) => +n.toFixed(2);

  // A ray leaves the centre as a thin wedge and swells into a round drop.
  function rayPath(length, bulb, halfAngle) {
    const slope = Math.tan((halfAngle * Math.PI) / 180);
    const centre = length - bulb;
    const neck = Math.max(centre - FLARE * bulb, centre * 0.25);
    const neckY = neck * slope;
    const c1x = neck + NECK * bulb;
    const c1y = c1x * slope;
    const c2x = centre - 0.75 * bulb;
    return (
      `M0 0L${round(neck)} ${round(neckY)}` +
      `C${round(c1x)} ${round(c1y)} ${round(c2x)} ${round(bulb)} ${round(centre)} ${round(bulb)}` +
      `A${round(bulb)} ${round(bulb)} 0 1 0 ${round(centre)} ${round(-bulb)}` +
      `C${round(c2x)} ${round(-bulb)} ${round(c1x)} ${round(-c1y)} ${round(neck)} ${round(-neckY)}Z`
    );
  }

  function rays(variant = "full", scale = 100) {
    const shape = VARIANTS[variant];
    const perQuadrant = shape.between.length + 1;
    const count = perQuadrant * 4;
    return Array.from({ length: count }, (_, index) => {
      const step = index % perQuadrant;
      const cardinal = index % (perQuadrant * 2) === 0 ? shape.vertical : shape.horizontal;
      const fraction = step === 0 ? cardinal : shape.between[step - 1];
      const length = fraction * scale;
      const bulb = length * (shape.bulb - shape.taper * (1 - fraction));
      return { angle: -90 + (index * 360) / count, length, bulb, d: rayPath(length, bulb, shape.halfAngle) };
    });
  }

  function viewBox(variant = "full", scale = 100, pad = 3) {
    let x = 0;
    let y = 0;
    for (const ray of rays(variant, scale)) {
      const a = (ray.angle * Math.PI) / 180;
      const reach = ray.length - ray.bulb;
      x = Math.max(x, Math.abs(Math.cos(a)) * reach + ray.bulb);
      y = Math.max(y, Math.abs(Math.sin(a)) * reach + ray.bulb);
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
