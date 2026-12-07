async function loadJSON(path) {
  const response = await fetch(path);

  if (!response.ok) {
    throw new Error(`Unable to load ${path}: HTTP ${response.status}`);
  }

  return response.json();
}

function calculateWelford(values) {
  let count = 0;
  let mean = 0;
  let m2 = 0;

  for (const value of values) {
    count += 1;
    const delta = value - mean;
    mean += delta / count;
    const delta2 = value - mean;
    m2 += delta * delta2;
  }

  return { count, mean, m2 };
}

function approximatelyEqual(a, b) {
  const tolerance = 1e-9 * (1 + Math.max(Math.abs(a), Math.abs(b)));
  return Math.abs(a - b) <= tolerance;
}

function showStatus(lines, className = "bad") {
  const status = document.getElementById("status");

  if (!status) {
    throw new Error("Required status element #status is missing.");
  }

  status.replaceChildren();
  status.className = `status ${className}`;

  for (const line of lines) {
    const paragraph = document.createElement("p");
    paragraph.textContent = line;
    status.appendChild(paragraph);
  }
}

function clearChart() {
  const canvas = document.getElementById("chart");

  if (!canvas) {
    throw new Error("Required canvas element #chart is missing.");
  }

  const context = canvas.getContext("2d");

  if (!context) {
    throw new Error("Canvas 2D context is unavailable.");
  }

  context.clearRect(0, 0, canvas.width, canvas.height);
}

function drawChart(scores, mean, stdDev) {
  const canvas = document.getElementById("chart");

  if (!canvas) {
    throw new Error("Required canvas element #chart is missing.");
  }

  const context = canvas.getContext("2d");

  if (!context) {
    throw new Error("Canvas 2D context is unavailable.");
  }

  context.clearRect(0, 0, canvas.width, canvas.height);

  const padding = 40;
  const width = canvas.width - padding * 2;
  const height = canvas.height - padding * 2;

  const values = [
    ...scores,
    mean - 3 * stdDev,
    mean + 3 * stdDev
  ];

  const min = Math.min(...values);
  const max = Math.max(...values);
  const range = max - min;

  if (!Number.isFinite(range) || range <= 0) {
    throw new Error("Chart range is not numerically valid.");
  }

  function yScale(value) {
    return padding + height -
      ((value - min) / range) * height;
  }

  function xScale(index) {
    return padding +
      (index / (scores.length - 1)) * width;
  }

  context.fillStyle = "rgba(56,139,253,0.2)";

  const upper = yScale(mean + stdDev);
  const lower = yScale(mean - stdDev);

  context.fillRect(
    padding,
    upper,
    width,
    lower - upper
  );

  context.strokeStyle = "#58a6ff";
  context.beginPath();
  context.moveTo(padding, yScale(mean));
  context.lineTo(padding + width, yScale(mean));
  context.stroke();

  context.strokeStyle = "#3fb950";
  context.beginPath();

  scores.forEach((value, index) => {
    const x = xScale(index);
    const y = yScale(value);

    if (index === 0) {
      context.moveTo(x, y);
    } else {
      context.lineTo(x, y);
    }
  });

  context.stroke();
}

async function main() {
  clearChart();

  showStatus([
    "Status: NOT EVALUATED",
    "Loading source data..."
  ]);

  try {
    const [raw, state] = await Promise.all([
      loadJSON("../core-scientific/attractor-field/raw-history.json"),
      loadJSON("../core-scientific/attractor-field/statistical-state.json")
    ]);

    if (!raw || !Array.isArray(raw.scores)) {
      throw new Error("Raw score history is missing or invalid.");
    }

    if (!state || typeof state !== "object") {
      throw new Error("Statistical state is missing or invalid.");
    }

    const scores = raw.scores;

    if (!scores.every(
      value => typeof value === "number" && Number.isFinite(value)
    )) {
      throw new Error("Score history contains non-finite values.");
    }

    if (
      !Number.isSafeInteger(state.count) ||
      state.count < 0 ||
      !Number.isFinite(state.mean) ||
      !Number.isFinite(state.m2) ||
      state.m2 < 0
    ) {
      throw new Error("Statistical state contains invalid metrics.");
    }

    if (state.count !== scores.length) {
      showStatus([
        "Status: NOT EVALUATED",
        "The raw-history count does not match the statistical-state count.",
        `Raw observations: ${scores.length}`,
        `State observations: ${state.count}`,
        "No decision is authorized."
      ]);

      return;
    }

    const minHistory =
      Number.isSafeInteger(state.minHistory) &&
      state.minHistory > 1
        ? state.minHistory
        : 10;

    if (scores.length < minHistory) {
      showStatus([
        "Status: NOT EVALUATED",
        `Insufficient observations: ${scores.length}`,
        `Minimum required observations: ${minHistory}`,
        "No acceptance or rejection decision is issued."
      ]);

      return;
    }

    const calculated = calculateWelford(scores);

    if (
      !approximatelyEqual(calculated.mean, state.mean) ||
      !approximatelyEqual(calculated.m2, state.m2)
    ) {
      showStatus([
        "Status: NOT EVALUATED",
        "Stored statistics do not match the raw score history.",
        "The dashboard will not substitute or silently repair source data.",
        "No decision is authorized."
      ]);

      return;
    }

    if (calculated.count < 2) {
      showStatus([
        "Status: NOT EVALUATED",
        "At least two observations are required for sample variance."
      ]);

      return;
    }

    const sampleVariance =
      calculated.m2 / (calculated.count - 1);

    if (!Number.isFinite(sampleVariance) || sampleVariance <= 0) {
      showStatus([
        "Status: NOT EVALUATED",
        "Sample variance is zero or invalid.",
        "A standardized score cannot be evaluated."
      ]);

      return;
    }

    const stdDev = Math.sqrt(sampleVariance);
    const latest = scores[scores.length - 1];
    const zScore = (latest - calculated.mean) / stdDev;

    if (!Number.isFinite(zScore)) {
      showStatus([
        "Status: NOT EVALUATED",
        "The standardized score is not finite."
      ]);

      return;
    }

    drawChart(scores, calculated.mean, stdDev);

    const withinDescriptiveThreshold = Math.abs(zScore) <= 3;

    showStatus([
      "Status: DESCRIPTIVE CHECK ONLY",
      `Observations: ${calculated.count}`,
      `Mean: ${calculated.mean.toFixed(6)}`,
      `Sample standard deviation: ${stdDev.toFixed(6)}`,
      `Latest standardized score: ${zScore.toFixed(6)}`,
      `Absolute z-score <= 3: ${withinDescriptiveThreshold}`,
      "This descriptive threshold is not a scientific acceptance test.",
      "No scientific claim, replication, or promotion is established."
    ], withinDescriptiveThreshold ? "good" : "bad");

  } catch (error) {
    clearChart();

    showStatus([
      "Status: NOT EVALUATED",
      `Reason: ${error.message}`,
      "No default acceptance decision is permitted."
    ]);
  }
}

main();
