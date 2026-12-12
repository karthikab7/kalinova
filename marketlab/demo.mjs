import { advance, queue, start } from "./replay.mjs";

const element = (id) => document.getElementById(id);
const currency = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR" });
const money = (paise) => currency.format(paise / 100);
const svg = element("chart");
const title = element("chart-label");
const status = element("status");
let state = start(50000);

function draw() {
  const visible = state.bars.slice(-28);
  const floor = Math.min(...visible.map((bar) => bar.low)) * .995;
  const ceiling = Math.max(...visible.map((bar) => bar.high)) * 1.005;
  const y = (price) => 238 - (price - floor) * 220 / (ceiling - floor);
  const spacing = 565 / visible.length;
  const x = (index) => 13 + (index + .5) * spacing;
  svg.replaceChildren(title);
  const add = (name, attributes, text) => {
    const node = document.createElementNS("http://www.w3.org/2000/svg", name);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
    if (text) node.textContent = text;
    svg.append(node);
  };
  for (let i = 0; i < 5; i++) {
    const price = floor + (ceiling - floor) * i / 4;
    const height = y(price);
    add("line", { x1: 10, x2: 580, y1: height, y2: height, stroke: "#cddbe5" });
    add("text", { x: 585, y: height + 5, fill: "#3d556b", "font-size": 14 }, String(Math.round(price / 100)));
  }
  visible.forEach((bar, i) => {
    const up = bar.close >= bar.open;
    const stroke = up ? "#087873" : "#ac3e36";
    const center = x(i);
    const width = Math.min(spacing * .56, 18);
    const top = Math.min(y(bar.open), y(bar.close));
    add("line", { x1: center, x2: center, y1: y(bar.low), y2: y(bar.high), stroke, "stroke-width": 2 });
    add("rect", { x: center - width / 2, y: top, width, height: Math.max(2, Math.abs(y(bar.open) - y(bar.close))), fill: up ? "#f7fafc" : stroke, stroke, "stroke-width": 2 });
  });
  if (element("average").checked) {
    const offset = state.bars.length - visible.length;
    const points = visible.flatMap((_, i) => {
      const end = offset + i + 1;
      if (end < 5) return [];
      const mean = state.bars.slice(end - 5, end).reduce((sum, bar) => sum + bar.close, 0) / 5;
      return [`${x(i)},${y(mean)}`];
    });
    add("polyline", { points: points.join(" "), fill: "none", stroke: "#664ca7", "stroke-width": 2 });
  }
}

function update() {
  const last = state.bars.at(-1);
  element("bar-number").textContent = `Session ${state.bars.length - 14}`;
  element("ohlc").textContent = `Open ${money(last.open)} · High ${money(last.high)} · Low ${money(last.low)} · Close ${money(last.close)}`;
  element("cash").textContent = money(state.cash);
  element("shares").textContent = new Intl.NumberFormat("en-IN").format(state.shares);
  element("equity").textContent = money(state.cash + state.shares * last.close);
  element("benchmark").textContent = money(state.initial * last.close / state.bars[13].close);
  element("queue").disabled = Boolean(state.pending);
  draw();
}

element("reset").addEventListener("submit", (event) => {
  event.preventDefault();
  state = start(Number(element("capital").value));
  status.textContent = "New fictional market and virtual balance.";
  update();
});
element("order").addEventListener("submit", (event) => {
  event.preventDefault();
  try {
    state = queue(state, element("side").value, Number(element("quantity").value));
    status.textContent = `Queued to ${state.pending.side} ${state.pending.quantity} shares at the next open.`;
    update();
  } catch (error) {
    status.textContent = error.message;
  }
});
element("advance").addEventListener("click", () => {
  const result = advance(state);
  state = result.state;
  if (result.fill) {
    const { side, quantity, price, fee } = result.fill;
    status.textContent = `Filled ${side} for ${quantity} shares at ${money(price)} each. Fee ${money(fee)}.`;
  } else {
    status.textContent = result.rejected ? "Order rejected. The virtual balance could not cover the fill and fee." : "Next candle revealed.";
  }
  update();
});
element("average").addEventListener("change", draw);
update();
