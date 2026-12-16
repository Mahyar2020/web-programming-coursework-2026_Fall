// The event is required. A room notice can supplement an event that is visible.
export function startEventPanel({ loadEvent, loadNotice, publish }) {
  let event = { status: "pending" };
  let notice = { status: "pending" };

  function show() {
    publish({
      event,
      notice: event.status === "ready" ? notice : { status: "hidden" },
    });
  }

  async function read(load, store) {
    let result;
    try {
      result = { status: "ready", text: await load() };
    } catch {
      result = { status: "failed" };
    }
    store(result);
    show();
  }

  show();
  const eventDone = read(loadEvent, result => { event = result; });
  const noticeDone = read(loadNotice, result => { notice = result; });
  return { eventDone, noticeDone };
}
