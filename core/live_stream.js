export function loadStateSnapshot(updateFn, options = {}) {
  if (typeof updateFn !== "function") {
    throw new TypeError("updateFn must be a function");
  }

  const url = options.url ?? "./public/live_truth.json";

  const maxRetries = Number.isInteger(options.maxRetries)
    ? Math.max(0, options.maxRetries)
    : 2;

  const retryDelayMs = Number.isFinite(options.retryDelayMs)
    ? Math.max(0, options.retryDelayMs)
    : 500;

  const scheduleRetry =
    options.scheduleRetry ??
    ((fn, delay) => setTimeout(fn, delay));

  const cancelRetry =
    options.cancelRetry ??
    (timer => clearTimeout(timer));

  let stopped = false;
  let retries = 0;
  let timer = null;
  let controller = null;
  let settled = false;
  let resolveDone;

  const done = new Promise(resolve => {
    resolveDone = resolve;
  });

  const finish = (status, error = null) => {
    if (settled) return;

    settled = true;

    resolveDone({
      status,
      error: error
        ? String(error.message ?? error)
        : null
    });
  };

  const stop = () => {
    if (stopped) return;

    stopped = true;

    if (timer !== null) {
      cancelRetry(timer);
    }

    controller?.abort();
    finish("stopped");
  };

  const attempt = async () => {
    if (stopped) {
      return finish("stopped");
    }

    controller = new AbortController();

    try {
      const response = await fetch(url, {
        cache: "no-store",
        signal: controller.signal
      });

      if (!response.ok) {
        throw new Error(
          `Snapshot request failed: HTTP ${response.status}`
        );
      }

      const data = await response.json();

      if (!stopped) {
        await updateFn(data);
      }

      finish("loaded");

    } catch (error) {
      if (stopped) {
        return finish("stopped");
      }

      if (retries >= maxRetries) {
        options.onError?.(error);
        return finish("failed", error);
      }

      const delay = retryDelayMs * (2 ** retries);

      retries += 1;

      timer = scheduleRetry(() => {
        timer = null;
        void attempt();
      }, delay);
    }
  };

  void attempt();

  return { stop, done };
}
