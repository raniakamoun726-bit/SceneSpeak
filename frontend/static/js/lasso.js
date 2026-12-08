/* =========================================================
   lasso.js
   Lets the user draw a circle (any shape) around an object on the
   photo with a finger or mouse, then crops that area.

   Points are stored from 0 to 1 (share of the photo's width and
   height), so they stay correct at any screen size.
   ========================================================= */

class Lasso {
  constructor(img, canvas, onChange) {
    this.img = img;
    this.canvas = canvas;
    this.ctx = canvas.getContext("2d");
    this.onChange = onChange || (() => {});
    this.points = [];
    this.drawing = false;
    this.done = false;
    this.dash = 0;

    canvas.addEventListener("pointerdown", e => this.start(e));
    canvas.addEventListener("pointermove", e => this.move(e));
    canvas.addEventListener("pointerup", e => this.end(e));
    canvas.addEventListener("pointercancel", e => this.end(e));
    new ResizeObserver(() => this.fit()).observe(img);
    this.animate();
  }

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
    try { this.canvas.setPointerCapture(e.pointerId); } catch (err) { /* keep drawing without capture */ }
    this.points = [this.point(e)];
    this.drawing = true;
    this.done = false;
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
    const b = this.box();
    // Too small (a tap or a tiny scribble): ask to draw again
    if (this.points.length < 6 || b.w < 0.04 || b.h < 0.04) {
      this.clear();
      this.onChange("too-small");
      return;
    }
    this.done = true;
    this.draw();
    this.onChange("done");
  }

  /* Select the whole photo */
  selectAll() {
    this.points = [[0, 0], [1, 0], [1, 1], [0, 1]];
    this.done = true;
    this.draw();
    this.onChange("done");
  }

  clear() {
    this.points = [];
    this.done = false;
    this.drawing = false;
    this.draw();
    this.onChange("cleared");
  }

  /* Bounding box of the drawn shape, from 0 to 1 */
  box() {
    const xs = this.points.map(p => p[0]), ys = this.points.map(p => p[1]);
    const x = Math.min(...xs), y = Math.min(...ys);
    return { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y };
  }

  path() {
    const { width: W, height: H } = this.canvas;
    this.ctx.beginPath();
    this.points.forEach(([x, y], i) => (i ? this.ctx.lineTo(x * W, y * H) : this.ctx.moveTo(x * W, y * H)));
    if (this.done) this.ctx.closePath();
  }

  draw() {
    const { ctx } = this, { width: W, height: H } = this.canvas;
    const dpr = window.devicePixelRatio || 1;
    ctx.clearRect(0, 0, W, H);
    if (!this.points.length) return;

    if (this.done) {
      // Darken everything outside the shape so the chosen object stands out
      ctx.save();
      ctx.fillStyle = "rgba(23, 33, 46, .5)";
      ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = "destination-out";
      this.path(); ctx.fill();
      ctx.restore();
    }
    ctx.lineJoin = ctx.lineCap = "round";
    this.path();
    ctx.strokeStyle = "rgba(255, 255, 255, .95)";
    ctx.lineWidth = 7 * dpr;
    ctx.setLineDash([]);
    ctx.stroke();
    this.path();
    ctx.strokeStyle = "#2F67C9";
    ctx.lineWidth = 4 * dpr;
    if (this.done) { ctx.setLineDash([10 * dpr, 8 * dpr]); ctx.lineDashOffset = -this.dash * dpr; }
    ctx.stroke();
  }

  /* Moving dashes ("marching ants") once the area is chosen */
  animate() {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const step = () => {
      if (this.done && !reduce) { this.dash = (this.dash + 0.6) % 36; this.draw(); }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  /* Crop the chosen area from the full-size photo.
     Returns { blob, url } with a JPEG of at most `maxSize` px on the long side. */
  crop(padding = 0.06, maxSize = 640) {
    const b = this.box();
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
}
