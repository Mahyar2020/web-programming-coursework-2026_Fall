export function createRequestView(protection, show, record = () => {}) {
  let latest = 0;
  let state = { owner: "", phase: "idle", title: "", busy: false };

  function update(patch) {
    state = { ...state, ...patch };
    show(state);
  }

  return async function run(label, load) {
    const request = ++latest;
    update({ owner: label, phase: "waiting", title: "", busy: true });
    record("started", label);
    try {
      const events = await load();
      if (protection === "none" || request === latest) {
        update({ owner: label, phase: "ready", title: events[0]?.title ?? "" });
        record("published", label);
      } else {
        record("ignored-result", label);
      }
    } catch {
      if (protection === "none" || request === latest) {
        update({ owner: label, phase: "error", title: "" });
        record("error", label);
      } else {
        record("ignored-error", label);
      }
    } finally {
      if (protection !== "full" || request === latest) {
        update({ busy: false });
        record("cleared", label);
      } else {
        record("ignored-cleanup", label);
      }
    }
  };
}
