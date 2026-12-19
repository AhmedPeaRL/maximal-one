async function loadLocalJSON(path) {
  const response = await fetch(path);

  if (!response.ok) {
    throw new Error(`LOCAL_DATA_UNAVAILABLE: ${path}`);
  }

  return response.json();
}

function drawChart(scores, mean, stdDev) {
  const canvas = document.getElementById("chart");

  if (!canvas) {
    throw new Error("CHART_CANVAS_NOT_FOUND");
  }

  const ctx = canvas.getContext("2d");

  if (!ctx) {
    throw new Error("CANVAS_CONTEXT_UNAVAILABLE");
  }

  ctx.clearRect(0, 0, canvas.width, canvas.height);

  if (scores.length === 0) {
    return;
  }

  const padding = 40;
  const width = canvas.width - padding * 2;
  const height = canvas.height - padding * 2;

  const values = [
    ...scores,
    mean,
    mean + stdDev,
    mean - stdDev
  ].filter(Number.isFinite);

  if (values.length === 0) {
    return;
  }

  let min = Math.min(...values);
  let max = Math.max(...values);

  if (min === max) {
    min -= 1;
    max += 1;
  }

  function yScale(value) {
    return padding + height -
      ((value - min) / (max - min)) * height;
  }

  function xScale(index) {
    const denominator = Math.max(1, scores.length - 1);
    return padding + (index / denominator) * width;
  }

  ctx.strokeStyle = "#58a6ff";
  ctx.beginPath();
  ctx.moveTo(padding, yScale(mean));
  ctx.lineTo(padding + width, yScale(mean));
  ctx.stroke();

  if (Number.isFinite(stdDev) && stdDev >= 0) {
    ctx.fillStyle = "rgba(56,139,253,0.15)";

    const upper = yScale(mean + stdDev);
    const lower = yScale(mean - stdDev);

    ctx.fillRect(
      padding,
      Math.min(upper, lower),
      width,
      Math.abs(lower - upper)
    );
  }

  ctx.strokeStyle = "#d7c7ff";
  ctx.beginPath();

  scores.forEach((value, index) => {
    const x = xScale(index);
    const y = yScale(value);

    if (index === 0) {
      ctx.moveTo(x, y);
    } else {
      ctx.lineTo(x, y);
    }
  });

  ctx.stroke();
}

function showStatus(message) {
  const status = document.getElementById("status");

  if (status) {
    status.textContent = message;
  }
}

async function main() {
  try {
    const [raw, state] = await Promise.all([
      loadLocalJSON(
        "../core-scientific/attractor-field/raw-history.json"
      ),
      loadLocalJSON(
        "../core-scientific/attractor-field/statistical-state.json"
      )
    ]);

    const scores = Array.isArray(raw.scores)
      ? raw.scores.filter(Number.isFinite)
      : [];

    const mean = Number.isFinite(state.mean)
      ? state.mean
      : null;

    const count = Number.isInteger(state.count)
      ? state.count
      : null;

    const stdDev =
      count !== null &&
      count > 1 &&
      Number.isFinite(state.m2) &&
      state.m2 >= 0
        ? Math.sqrt(state.m2 / (count - 1))
        : null;

    if (mean !== null && stdDev !== null) {
      drawChart(scores, mean, stdDev);
    }

    if (count === 0 || scores.length === 0) {
      showStatus(
        "Observations: 0 or unavailable.\n" +
        "Chart: no observations to display.\n" +
        "Scientific verdict: NOT AVAILABLE."
      );
      return;
    }

    showStatus(
      `Stored observation count: ${count ?? "UNKNOWN"}\n` +
      `Available scores: ${scores.length}\n` +
      `Mean: ${mean ?? "UNAVAILABLE"}\n` +
      `Standard deviation: ${stdDev ?? "UNAVAILABLE"}\n` +
      "Display status: DESCRIPTIVE ONLY.\n" +
      "Scientific verdict: NOT AVAILABLE."
    );

  } catch (error) {
    showStatus(
      "LOCAL DATA UNAVAILABLE.\n" +
      "No scientific verdict was produced.\n" +
      String(error.message || error)
    );
  }
}

main();
