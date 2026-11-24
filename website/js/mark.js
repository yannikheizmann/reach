(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.ReachMark = factory();
})(typeof self !== "undefined" ? self : this, function () {
  const RAY_COUNT = 24;
  const VERTICAL = 1;
  const HORIZONTAL = 0.82;
  // Lengths of the five rays between two cardinal rays, as a fraction of the longest ray.
  const BETWEEN = [0.5, 0.34, 0.64, 0.34, 0.5];
  const HALF_ANGLE = 3.2;
  const FLARE = 3.4;
  const NECK = 1.9;

  const round = (n) => +n.toFixed(2);

  function lengthOf(index) {
    const step = index % 6;
    if (step === 0) return index % 12 === 0 ? VERTICAL : HORIZONTAL;
    return BETWEEN[step - 1];
  }

  // A ray leaves the centre as a thin wedge and swells into a round drop.
  function rayPath(length, bulb) {
    const slope = Math.tan((HALF_ANGLE * Math.PI) / 180);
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

  function rays(scale = 100) {
    return Array.from({ length: RAY_COUNT }, (_, index) => {
      const fraction = lengthOf(index);
      const length = fraction * scale;
      const bulb = length * (0.145 - 0.035 * (1 - fraction));
      return { angle: -90 + (index * 360) / RAY_COUNT, length, bulb, d: rayPath(length, bulb) };
    });
  }

  function viewBox(scale = 100, pad = 3) {
    let x = 0;
    let y = 0;
    for (const ray of rays(scale)) {
      const a = (ray.angle * Math.PI) / 180;
      const reach = ray.length - ray.bulb;
      x = Math.max(x, Math.abs(Math.cos(a)) * reach + ray.bulb);
      y = Math.max(y, Math.abs(Math.sin(a)) * reach + ray.bulb);
    }
    const w = Math.ceil(x + pad);
    const h = Math.ceil(y + pad);
    return `${-w} ${-h} ${2 * w} ${2 * h}`;
  }

  function markup(scale = 100) {
    return rays(scale)
      .map((ray) => `<path transform="rotate(${round(ray.angle)})" d="${ray.d}"/>`)
      .join("");
  }

  return { rays, viewBox, markup };
});
