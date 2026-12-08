/* =========================================================
   lasso.js
   Lets the user draw circles (any shape) around up to MAX objects
   on the photo with a finger or mouse, then crops each area.

   Points are stored from 0 to 1 (share of the photo's width and
   height), so they stay correct at any screen size.
   ========================================================= */

class Lasso {
  constructor(img, canvas, onChange, max = 3) {
    this.img = img;
    this.canvas = canvas;
    this.ctx = canvas.getContext("2d");
    this.onChange = onChange || (() => {});
    this.max = max;
    this.shapes = [];     // finished shapes, each a list of [x, y]
    this.points = [];     // the shape being drawn right now
    this.drawing = false;
    this.dash = 0;

    canvas.addEventListener("pointerdown", e => this.start(e));
    canvas.addEventListener("pointermove", e => this.move(e));
    canvas.addEventListener("pointerup", e => this.end(e));
    canvas.addEventListener("pointercancel", e => this.end(e));
    new ResizeObserver(() => this.fit()).observe(img);
    this.animate();
  }

  get count() { return this.shapes.length; }

  /* Match the canvas pixels to the photo's size on screen (sharp on phones) */
  fit() {
    const r = this.img.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    this.canvas.width = Math.max(1, Math.round(r.width * dpr));
    this.canvas.height = Math.max(1, Math.round(r.height * dpr));
    this.draw();
  }

  point(e) {
    const r = this.canvas.getBoundingClientRect();
    return [Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)), Math.min(1, Math.max(0, (e.clientY - r.top) / r.height))];
  }

  start(e) {
    e.preventDefault();
    if (this.shapes.length >= this.max) { this.onChange("limit"); return; }
    try { this.canvas.setPointerCapture(e.pointerId); } catch (err) { /* keep drawing without capture */ }
    this.points = [this.point(e)];
    this.drawing = true;
    this.onChange("drawing");
  }

  move(e) {
    if (!this.drawing) return;
    const p = this.point(e), last = this.points[this.points.length - 1];
    if (Math.hypot(p[0] - last[0], p[1] - last[1]) > 0.004) { this.points.push(p); this.draw(); }
  }

  end() {
    if (!this.drawing) return;
    this.drawing = false;
    const b = Lasso.box(this.points);
    const ok = this.points.length >= 6 && b.w >= 0.04 && b.h >= 0.04;
    if (ok) this.shapes.push(this.points);
    this.points = [];
    this.draw();
    this.onChange(ok ? "done" : "too-small");
  }

  /* The whole photo as one area (replaces any circles) */
  selectAll() {
    this.shapes = [[[0, 0], [1, 0], [1, 1], [0, 1]]];
    this.draw();
    this.onChange("done");
  }

  undo() {
    this.shapes.pop();
    this.draw();
    this.onChange(this.shapes.length ? "done" : "cleared");
  }

  clear() {
    this.shapes = [];
    this.points = [];
    this.drawing = false;
    this.draw();
    this.onChange("cleared");
  }

  /* Bounding box of a shape, from 0 to 1 */
  static box(points) {
    const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
    const x = Math.min(...xs), y = Math.min(...ys);
    return { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y };
  }

  path(points, closed) {
    const { width: W, height: H } = this.canvas;
    this.ctx.beginPath();
    points.forEach(([x, y], i) => (i ? this.ctx.lineTo(x * W, y * H) : this.ctx.moveTo(x * W, y * H)));
    if (closed) this.ctx.closePath();
  }

  stroke(points, closed) {
    const { ctx } = this, dpr = window.devicePixelRatio || 1;
    ctx.lineJoin = ctx.lineCap = "round";
    this.path(points, closed);
    ctx.strokeStyle = "rgba(255, 255, 255, .95)"; ctx.lineWidth = 7 * dpr; ctx.setLineDash([]); ctx.stroke();
    this.path(points, closed);
    ctx.strokeStyle = "#2F67C9"; ctx.lineWidth = 4 * dpr;
    if (closed) { ctx.setLineDash([10 * dpr, 8 * dpr]); ctx.lineDashOffset = -this.dash * dpr; }
    ctx.stroke();
    ctx.setLineDash([]);
  }

  /* Number badge (1, 2, 3) at the top-left of each finished shape */
  badge(points, n) {
    const { ctx } = this, { width: W, height: H } = this.canvas, dpr = window.devicePixelRatio || 1;
    const b = Lasso.box(points);
    const r = 13 * dpr;
    const x = Math.min(W - r - 4, Math.max(r + 4, b.x * W + r * 0.4));
    const y = Math.min(H - r - 4, Math.max(r + 4, b.y * H + r * 0.4));
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fillStyle = "#2F67C9"; ctx.fill();
    ctx.lineWidth = 3 * dpr; ctx.strokeStyle = "#fff"; ctx.stroke();
    ctx.fillStyle = "#fff"; ctx.font = `700 ${14 * dpr}px "Atkinson Hyperlegible Next", sans-serif`;
    ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.fillText(String(n), x, y + dpr);
  }

  draw() {
    const { ctx } = this, { width: W, height: H } = this.canvas;
    ctx.clearRect(0, 0, W, H);
    if (this.shapes.length) {
      // Darken everything outside the chosen shapes so the objects stand out
      ctx.save();
      ctx.fillStyle = "rgba(23, 33, 46, .5)";
      ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = "destination-out";
      this.shapes.forEach(s => { this.path(s, true); ctx.fill(); });
      ctx.restore();
    }
    this.shapes.forEach(s => this.stroke(s, true));
    if (this.shapes.length > 1) this.shapes.forEach((s, i) => this.badge(s, i + 1));
    if (this.points.length) this.stroke(this.points, false);
  }

  /* Moving dashes ("marching ants") on the chosen areas */
  animate() {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const step = () => {
      if (this.shapes.length && !this.drawing && !reduce) { this.dash = (this.dash + 0.6) % 36; this.draw(); }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  /* Crop one shape from the full-size photo.
     Returns { blob, url } with a JPEG of at most `maxSize` px on the long side. */
  cropShape(points, padding = 0.06, maxSize = 640) {
    const b = Lasso.box(points);
    const nw = this.img.naturalWidth, nh = this.img.naturalHeight;
    const x = Math.max(0, b.x - padding * b.w), y = Math.max(0, b.y - padding * b.h);
    const w = Math.min(1 - x, b.w * (1 + 2 * padding)), h = Math.min(1 - y, b.h * (1 + 2 * padding));
    const sx = x * nw, sy = y * nh, sw = w * nw, sh = h * nh;
    const scale = Math.min(1, maxSize / Math.max(sw, sh));
    const out = document.createElement("canvas");
    out.width = Math.max(1, Math.round(sw * scale));
    out.height = Math.max(1, Math.round(sh * scale));
    const c = out.getContext("2d");
    c.fillStyle = "#fff"; c.fillRect(0, 0, out.width, out.height);
    c.drawImage(this.img, sx, sy, sw, sh, 0, 0, out.width, out.height);
    return new Promise(resolve => out.toBlob(blob => resolve({ blob, url: URL.createObjectURL(blob) }), "image/jpeg", 0.9));
  }

  /* Crop every chosen shape, in the order they were drawn */
  crops() { return Promise.all(this.shapes.map(s => this.cropShape(s))); }
}
