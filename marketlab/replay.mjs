const scale = 10000;
const spread = 5;
const feeRate = 10;

export function candle(previous, random = Math.random) {
  const open = Math.max(100, Math.round(previous * (1 + (random() - .5) * .031)));
  const close = Math.max(100, Math.round(open * (1 + (random() - .485) * .077)));
  const high = Math.round(Math.max(open, close) * (1 + random() * .023));
  const low = Math.max(1, Math.round(Math.min(open, close) * (1 - random() * .023)));
  return { open, high, low, close };
}

export function start(capital, random = Math.random) {
  if (![10000, 25000, 50000, 100000].includes(capital)) throw new Error("Choose a listed starting balance.");
  const bars = [candle(42000, random)];
  while (bars.length < 14) bars.push(candle(bars.at(-1).close, random));
  return { initial: capital * 100, cash: capital * 100, shares: 0, bars, pending: null };
}

export function queue(state, side, quantity) {
  if (state.pending) throw new Error("Advance to process the pending order.");
  if (!["buy", "sell"].includes(side) || !Number.isSafeInteger(quantity) || quantity < 1 || quantity > 100000) {
    throw new Error("Enter a share quantity between 1 and 1,00,000.");
  }
  if (side === "sell" && quantity > state.shares) throw new Error("You can only sell shares you hold.");
  return { ...state, pending: { side, quantity } };
}

export function advance(state, random = Math.random) {
  const bar = candle(state.bars.at(-1).close, random);
  const { pending } = state;
  const next = { ...state, pending: null, bars: [...state.bars, bar] };
  if (!pending) return { state: next };
  const { side, quantity } = pending;
  const direction = side === "buy" ? 1 : -1;
  const price = Math.round(bar.open * (scale + direction * spread) / scale);
  const gross = price * quantity;
  const fee = Math.round(gross * feeRate / scale);
  if (direction === 1 && gross + fee > state.cash) return { state: next, rejected: true };
  next.cash -= direction * gross + fee;
  next.shares += direction * quantity;
  return { state: next, fill: { side, quantity, price, fee } };
}
