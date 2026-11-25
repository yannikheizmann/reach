(() => {
  "use strict";

  // Set these once the app and the web preview exist. While empty, the buttons say "soon".
  const LINKS = {
    download: "",
    preview: "",
  };

  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const clamp = (value, min = 0, max = 1) => Math.min(max, Math.max(min, value));
  const lerp = (a, b, t) => a + (b - a) * t;
  const easeOut = (t) => 1 - Math.pow(1 - t, 3);
  const easeOutBack = (t) => 1 + 2.4 * Math.pow(t - 1, 3) + 1.4 * Math.pow(t - 1, 2);
  const noise = (n) => {
    const x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
    return x - Math.floor(x);
  };

  function whenVisible(element, onChange, options = { threshold: 0.2 }) {
    if (!element) return;
    new IntersectionObserver((entries) => {
      for (const entry of entries) onChange(entry.isIntersecting);
    }, options).observe(element);
  }

  /* ---------- download / preview links ---------- */

  const toast = $("#toast");
  let toastTimer;
  function notify(message) {
    toast.textContent = message;
    toast.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("is-on"), 3200);
  }

  const NOT_YET = {
    download: "The app isn't out yet. This is where the download will live.",
    preview: "The web preview isn't live yet. This is where it will open.",
  };

  for (const anchor of $$("[data-link]")) {
    const kind = anchor.dataset.link;
    if (LINKS[kind]) {
      anchor.href = LINKS[kind];
      anchor.dataset.live = "";
      if (kind === "preview") {
        anchor.target = "_blank";
        anchor.rel = "noopener";
      }
    } else if (anchor.closest("#get")) {
      anchor.addEventListener("click", (event) => {
        event.preventDefault();
        notify(NOT_YET[kind]);
      });
    }
  }

  /* ---------- nav + reveals ---------- */

  const nav = $("#nav");
  const onScrollNav = () => nav.classList.toggle("is-scrolled", scrollY > 40);
  addEventListener("scroll", onScrollNav, { passive: true });
  onScrollNav();

  const revealer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add("is-in");
        revealer.unobserve(entry.target);
      }
    },
    { threshold: 0.12, rootMargin: "0px 0px -6% 0px" },
  );
  for (const element of $$("[data-reveal]")) revealer.observe(element);

  /* ---------- logo bloom ---------- */

  const bloom = $("#bloom");
  if (bloom && window.ReachMark) {
    bloom.innerHTML = ReachMark.rays()
      .map((ray, i) => `<g transform="rotate(${ray.angle})"><path class="ray" style="--i:${i}" d="${ray.d}"/></g>`)
      .join("");
    revealer.observe(bloom);
  }

  /* ---------- story: words fill in as you scroll ---------- */

  const storyLines = $$("[data-words]").map((line) => {
    const words = line.textContent.trim().split(/\s+/);
    line.textContent = "";
    const spans = words.map((word, i) => {
      const span = document.createElement("span");
      span.className = "w";
      span.textContent = word;
      line.append(span, i < words.length - 1 ? " " : "");
      return span;
    });
    return { line, spans };
  });

  function paintStory() {
    const viewport = innerHeight;
    for (const { line, spans } of storyLines) {
      const rect = line.getBoundingClientRect();
      if (rect.bottom < -80 || rect.top > viewport + 80) continue;
      const progress = clamp((viewport * 0.86 - rect.top) / (viewport * 0.42));
      spans.forEach((span, i) => {
        const lit = clamp(progress * (spans.length + 1.5) - i);
        span.style.opacity = (0.13 + 0.87 * lit).toFixed(3);
      });
    }
  }
  if (!reduceMotion && storyLines.length) {
    let queued = false;
    const request = () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => {
        queued = false;
        paintStory();
      });
    };
    addEventListener("scroll", request, { passive: true });
    addEventListener("resize", request);
    paintStory();
  }

  /* ---------- radial research graph ---------- */

  const SVG_NS = "http://www.w3.org/2000/svg";
  function svgEl(name, attributes, parent) {
    const element = document.createElementNS(SVG_NS, name);
    for (const key in attributes) element.setAttribute(key, attributes[key]);
    parent.append(element);
    return element;
  }

  const RING_STEPS = [0, 1, 1.85, 2.56, 3.1];
  // The root of every graph is the logo; its arms are this many node radii long.
  const ROOT_MARK = 2.6;

  class RadialGraph {
    constructor(svg, tree, options) {
      this.svg = svg;
      this.o = {
        ring: 100,
        radii: [9, 6.5, 5, 4],
        drift: 5,
        parallax: 0,
        labelDepth: 0,
        stagger: 55,
        growEvery: 1500,
        hold: 4200,
        rotate: -90,
        onGrow: null,
        ...options,
      };
      this.nodes = [];
      this.added = [];
      this.clock = 0;
      this.pointer = { x: 0, y: 0 };
      this.eased = { x: 0, y: 0 };
      this.running = false;
      this.layout(tree);
      this.build();
      this.introEnd = this.nodes.length * this.o.stagger + 700;
      if (reduceMotion) {
        for (const node of this.nodes) node.t = 1;
        this.render();
      } else {
        this.render();
        whenVisible(svg, (visible) => (visible ? this.play() : this.pause()), { threshold: 0.05 });
      }
    }

    layout(tree) {
      const countLeaves = (node) =>
        (node.leaves = node.kids && node.kids.length ? node.kids.reduce((sum, kid) => sum + countLeaves(kid), 0) : 1);
      countLeaves(tree);

      const place = (source, depth, from, to, parent) => {
        const order = this.nodes.length;
        const angle = (from + to) / 2;
        const wobble = depth ? 1 + (noise(order) * 2 - 1) * 0.07 : 0;
        const radius = RING_STEPS[depth] * this.o.ring * wobble;
        const node = {
          ...source,
          depth,
          parent,
          order,
          angle,
          x: Math.cos(angle) * radius,
          y: Math.sin(angle) * radius,
          phase: noise(order + 0.5) * Math.PI * 2,
          speed: 0.22 + noise(order + 0.25) * 0.3,
          t: 0,
          shown: false,
        };
        this.nodes.push(node);
        if (node.added) this.added.push(node);
        let cursor = from;
        for (const kid of source.kids || []) {
          const span = ((to - from) * kid.leaves) / source.leaves;
          place(kid, depth + 1, cursor, cursor + span, node);
          cursor += span;
        }
      };
      const start = (this.o.rotate * Math.PI) / 180;
      place(tree, 0, start, start + Math.PI * 2, null);
    }

    build() {
      const edges = svgEl("g", {}, this.svg);
      const nodes = svgEl("g", {}, this.svg);
      for (const node of this.nodes) {
        const radius = this.o.radii[Math.min(node.depth, this.o.radii.length - 1)];
        if (node.parent) node.edge = svgEl("line", { class: node.added ? "e e--added" : "e" }, edges);
        node.g = svgEl("g", { class: `n n--${node.type}${node.added ? " n--added" : ""}` }, nodes);
        if (node.added) {
          svgEl("circle", { class: "n__halo", r: radius + 4 }, node.g);
          svgEl("circle", { class: "n__ring", r: radius + 3.5 }, node.g);
        }
        svgEl("circle", { class: "n__select", r: radius + 7 }, node.g);
        if (node.depth) svgEl("circle", { class: "n__dot", r: radius }, node.g);
        else svgEl("use", { class: "n__mark", href: "#mark-small", transform: `scale(${(radius * ROOT_MARK) / 100})` }, node.g);
        if (node.label && (node.depth <= this.o.labelDepth || node.added)) {
          const [x, y] = this.labelOffset(node, radius + 9);
          const side = Math.abs(x) < (radius + 9) * 0.35 ? "middle" : x > 0 ? "start" : "end";
          const baseline = y > 4 ? 8 : y < -4 ? 0 : 3.6;
          const attributes = { x: x.toFixed(1), y: (y + baseline).toFixed(1), "text-anchor": side };
          svgEl("text", { class: "n__label", ...attributes }, node.g).textContent = node.label;
        }
      }
    }

    // Leaves are labelled outwards; inner nodes sideways, clear of the edges to their parent and children.
    labelOffset(node, gap) {
      if (!node.depth) return [0, (gap - 9) * ROOT_MARK + 6];
      if (!node.kids.length) return [Math.cos(node.angle) * gap, Math.sin(node.angle) * gap];
      const up = Math.cos(node.angle) > 0 ? -1 : 1;
      return [-Math.sin(node.angle) * gap * up, Math.cos(node.angle) * gap * up];
    }

    play() {
      if (this.running) return;
      this.running = true;
      this.last = performance.now();
      const frame = (now) => {
        if (!this.running) return;
        const dt = Math.min(now - this.last, 50);
        this.last = now;
        this.clock += dt;
        this.update(dt);
        this.render();
        requestAnimationFrame(frame);
      };
      requestAnimationFrame(frame);
    }

    pause() {
      this.running = false;
    }

    update(dt) {
      const { growEvery, hold, stagger } = this.o;
      const growSpan = this.added.length * growEvery;
      const cycle = growSpan + hold + 1500;
      const phase = this.clock > this.introEnd ? (this.clock - this.introEnd) % cycle : -1;

      for (const node of this.nodes) {
        let target;
        if (node.added) {
          const index = this.added.indexOf(node);
          target = phase >= index * growEvery + 300 && phase < growSpan + hold;
        } else {
          target = this.clock >= node.order * stagger;
        }
        if (target && !node.shown && node.added && this.o.onGrow) this.o.onGrow(node);
        node.shown = target;
        node.t = clamp(node.t + (dt / (target ? 800 : 500)) * (target ? 1 : -1));
      }
      this.eased.x = lerp(this.eased.x, this.pointer.x, 0.05);
      this.eased.y = lerp(this.eased.y, this.pointer.y, 0.05);
    }

    render() {
      const time = this.clock / 1000;
      const { drift, parallax } = this.o;
      for (const node of this.nodes) {
        const amplitude = drift * (0.35 + node.depth * 0.3);
        const ownX = Math.sin(time * node.speed + node.phase) * amplitude;
        const ownY = Math.cos(time * node.speed * 0.9 + node.phase * 1.3) * amplitude;
        node.dx = (node.parent ? node.parent.dx * 0.85 : 0) + ownX;
        node.dy = (node.parent ? node.parent.dy * 0.85 : 0) + ownY;
        node.cx = node.x + node.dx + this.eased.x * parallax * node.depth;
        node.cy = node.y + node.dy + this.eased.y * parallax * node.depth;

        const scale = node.t <= 0 ? 0 : easeOutBack(node.t);
        node.g.setAttribute("transform", `translate(${node.cx.toFixed(2)} ${node.cy.toFixed(2)}) scale(${scale.toFixed(3)})`);
        if (node.edge) {
          const reach = easeOut(node.t);
          node.edge.setAttribute("x1", node.parent.cx.toFixed(2));
          node.edge.setAttribute("y1", node.parent.cy.toFixed(2));
          node.edge.setAttribute("x2", lerp(node.parent.cx, node.cx, reach).toFixed(2));
          node.edge.setAttribute("y2", lerp(node.parent.cy, node.cy, reach).toFixed(2));
          node.edge.style.opacity = reach.toFixed(3);
        }
      }
    }

    select(node) {
      for (const other of this.nodes) other.g.classList.toggle("is-selected", other === node);
    }
  }

  const N = (type, kids = [], extra = {}) => ({ type, kids, ...extra });
  const A = (type, kids = [], extra = {}) => ({ type, kids, added: true, ...extra });

  const heroTree = N("goal", [
    N("field", [
      N("field", [N("proven"), N("field"), A("hypothesis")]),
      N("hypothesis", [N("proven"), A("proven")]),
      N("field"),
    ]),
    N("field", [N("field", [N("field"), N("open")]), N("proven", [N("field"), A("open"), N("field")])]),
    N("field", [
      N("hypothesis", [N("dead"), A("proven")]),
      N("field"),
      N("field", [N("field"), N("proven")]),
      A("hypothesis", [A("proven")]),
    ]),
    N("field", [N("field", [N("proven"), N("dead")]), N("open"), N("field", [A("hypothesis"), N("field")])]),
    N("field", [N("proven", [N("field"), N("field")]), N("field", [N("open"), A("dead")])]),
    N("field", [N("field"), N("hypothesis", [N("field"), A("proven"), A("open")]), N("field", [N("field")])]),
  ]);

  const heroSvg = $("#hero-graph");
  if (heroSvg) {
    const hero = new RadialGraph(heroSvg, heroTree, {
      ring: 150,
      radii: [13, 9, 6.5, 5],
      drift: 7,
      parallax: 7,
      growEvery: 1300,
      hold: 5200,
    });
    const card = heroSvg.closest(".hero__card");
    card.addEventListener("pointermove", (event) => {
      const rect = card.getBoundingClientRect();
      hero.pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
      hero.pointer.y = ((event.clientY - rect.top) / rect.height) * 2 - 1;
    });
    card.addEventListener("pointerleave", () => (hero.pointer.x = hero.pointer.y = 0));
  }

  const miniSvg = $("#mini-graph");
  if (miniSvg) {
    new RadialGraph(
      miniSvg,
      N("goal", [
        N("field", [N("proven", [N("field"), A("hypothesis")]), N("field")]),
        N("field", [N("field", [N("open"), A("proven")]), N("hypothesis")]),
        N("field", [N("proven"), N("field", [A("open"), N("field")])]),
        N("field", [N("hypothesis", [N("proven"), A("proven")]), N("dead")]),
        N("field", [N("field"), N("open", [A("hypothesis")])]),
      ]),
      { ring: 78, radii: [9.5, 7, 5.4, 4.6], drift: 3, growEvery: 900, hold: 3400, stagger: 40 },
    );
  }

  /* ---------- app mockup ---------- */

  const TYPE_NAMES = { hypothesis: "hypothesis", proven: "result", open: "open question", dead: "dead end" };
  const detail = $("#detail");
  function showDetail(meta, type) {
    if (!detail || !meta) return;
    detail.classList.add("is-swapping");
    setTimeout(() => {
      const tag = $('[data-detail="type"]', detail);
      tag.className = `tag tag--${type}`;
      tag.textContent = TYPE_NAMES[type];
      $('[data-detail="when"]', detail).textContent = `added by agent · ${meta.when}`;
      $('[data-detail="title"]', detail).textContent = meta.title;
      $('[data-detail="summary"]', detail).textContent = meta.summary;
      $('[data-detail="evidence"]', detail).textContent = meta.evidence;
      detail.classList.remove("is-swapping");
    }, 260);
  }

  const appSvg = $("#app-graph");
  if (appSvg) {
    const appTree = N(
      "goal",
      [
        N(
          "field",
          [
            N("proven", [N("field"), N("field")]),
            N("hypothesis", [
              N("proven"),
              A("hypothesis", [], {
                label: "H-12",
                meta: {
                  when: "day 9",
                  title: "Region adjacency predicts pruning order",
                  summary: "Neurons whose linear regions share the most boundaries can be removed first with the least change in output.",
                  evidence: "exp-031 · exp-034",
                },
              }),
            ]),
            N("field"),
          ],
          { label: "piecewise-linear" },
        ),
        N(
          "field",
          [
            N("field", [
              N("open"),
              A("proven", [], {
                label: "R-08",
                meta: {
                  when: "day 8",
                  title: "The region-count bound holds out of sample",
                  summary: "Checked on five unseen seeds and two wider architectures. No violations found.",
                  evidence: "exp-030 · 5 of 5 seeds",
                },
              }),
            ]),
            N("dead"),
          ],
          { label: "algebraic topology" },
        ),
        N(
          "field",
          [
            N("hypothesis", [
              A("open", [], {
                label: "Q-05",
                meta: {
                  when: "day 9",
                  title: "Does the bound survive beyond depth 8?",
                  summary: "Every experiment so far stops at eight layers. The proof sketch does not obviously extend.",
                  evidence: "raised by audit-04",
                },
              }),
              N("field"),
            ]),
            N("proven"),
          ],
          { label: "compression" },
        ),
        N(
          "field",
          [
            N("field", [N("proven")]),
            N("open"),
            A("dead", [], {
              label: "D-03",
              meta: {
                when: "day 7",
                title: "Tree depth does not bound region count",
                summary: "A counter-example at width 16 rules this direction out. Recorded so nobody tries it again.",
                evidence: "exp-029 · counter-example",
              },
            }),
          ],
          { label: "interpretability" },
        ),
      ],
      { label: "goal" },
    );
    const appGraph = new RadialGraph(appSvg, appTree, {
      ring: 84,
      radii: [10, 7.5, 6, 5],
      drift: 2.5,
      labelDepth: 1,
      rotate: -62,
      growEvery: 3000,
      hold: 3600,
      stagger: 45,
      onGrow(node) {
        appGraph.select(node);
        showDetail(node.meta, node.type);
      },
    });
    if (reduceMotion) appGraph.select(appGraph.added[0]);
  }

  const app = $("#app-mock");
  const tabs = $(".tabs");
  const VIEWS = ["map", "review", "goal"];
  const reviewRows = $$("#review li");
  const reviewCounts = $$("[data-review-count]");
  const REVIEW_TOTAL = 7;
  let reviewTimer;

  function runReview() {
    clearInterval(reviewTimer);
    let accepted = 0;
    const paint = () => {
      reviewRows.forEach((row, i) => row.classList.toggle("is-accepted", i < accepted));
      for (const count of reviewCounts) count.textContent = REVIEW_TOTAL - accepted;
    };
    paint();
    if (reduceMotion) return;
    reviewTimer = setInterval(() => {
      accepted = accepted > reviewRows.length ? 0 : accepted + 1;
      if (accepted <= reviewRows.length) paint();
    }, 1150);
  }

  function setView(view) {
    if (!app) return;
    app.dataset.view = view;
    tabs.style.setProperty("--tab", VIEWS.indexOf(view));
    for (const button of $$("[data-view]", tabs.parentElement)) {
      if (button === app) continue;
      const active = button.dataset.view === view;
      button.classList.toggle("is-active", active);
      if (button.hasAttribute("role")) button.setAttribute("aria-selected", active);
    }
    if (view === "review") runReview();
    else clearInterval(reviewTimer);
  }

  if (app && tabs) {
    let autoTimer;
    let userChose = false;
    const cycle = () => setView(VIEWS[(VIEWS.indexOf(app.dataset.view) + 1) % VIEWS.length]);
    for (const button of $$("button[data-view]", tabs.parentElement)) {
      button.addEventListener("click", () => {
        userChose = true;
        clearInterval(autoTimer);
        setView(button.dataset.view);
      });
    }
    whenVisible(
      app,
      (visible) => {
        clearInterval(autoTimer);
        if (visible && !userChose && !reduceMotion) autoTimer = setInterval(cycle, 9000);
      },
      { threshold: 0.35 },
    );
  }

  /* ---------- goal typing ---------- */

  const typed = $("#typed");
  if (typed) {
    const goals = [
      "Find a better way to write down a neural network.",
      "Can a decision tree explain what a network computes?",
      "Which training tricks survive at ten times the scale?",
    ];
    if (reduceMotion) {
      typed.textContent = goals[0];
    } else {
      let goal = 0;
      let length = 0;
      let deleting = false;
      let timer;
      const step = () => {
        const text = goals[goal];
        length += deleting ? -2 : 1;
        typed.textContent = text.slice(0, Math.max(0, length));
        let wait = deleting ? 16 : 34 + noise(length) * 46;
        if (!deleting && length >= text.length) {
          deleting = true;
          wait = 2600;
        } else if (deleting && length <= 0) {
          deleting = false;
          goal = (goal + 1) % goals.length;
          wait = 500;
        }
        timer = setTimeout(step, wait);
      };
      whenVisible(typed.closest(".card"), (visible) => {
        clearTimeout(timer);
        if (visible) step();
      });
    }
  }

  /* ---------- long run counter ---------- */

  const run = $("#run");
  if (run) {
    const part = (name) => $(`[data-run="${name}"]`, run);
    const state = $(".run__state", run);
    const DAYS = 14;
    const paint = (day) => {
      part("day").textContent = day;
      part("bar").style.width = `${(day / DAYS) * 100}%`;
      part("hyp").textContent = Math.round(day * 0.86);
      part("exp").textContent = Math.round(day * 2.36);
      part("dead").textContent = Math.round(day * 0.5);
      state.lastChild.textContent = day === DAYS ? "complete" : "running";
    };
    if (reduceMotion) {
      paint(9);
    } else {
      let day = 1;
      let pause = 0;
      let timer;
      paint(day);
      whenVisible(run, (visible) => {
        clearInterval(timer);
        if (!visible) return;
        timer = setInterval(() => {
          if (day === DAYS && pause++ < 4) return;
          pause = 0;
          day = day === DAYS ? 1 : day + 1;
          paint(day);
        }, 620);
      });
    }
  }
})();
