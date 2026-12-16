import { startEventPanel } from "./panel.js";

const byId = id => document.getElementById(id);
const start = byId("start");
const eventOutput = byId("event-output");
const noticeOutput = byId("notice-output");
const trace = byId("panel-trace");

function display(element, state) {
  element.dataset.state = state.status;
  element.textContent = state.text ?? element.dataset[state.status];
}

function publish({ event, notice }) {
  display(eventOutput, event);
  display(noticeOutput, notice);
  const entry = document.createElement("li");
  entry.textContent = `${eventOutput.textContent} · ${noticeOutput.textContent}`;
  trace.append(entry);
}

function startTrial() {
  start.disabled = true;
  trace.replaceChildren();
  const event = Promise.withResolvers();
  const notice = Promise.withResolvers();
  const { eventDone, noticeDone } = startEventPanel({
    loadEvent: () => event.promise,
    loadNotice: () => notice.promise,
    publish,
  });

  function enable(name, gate) {
    const input = byId(`${name}-input`);
    const pass = byId(`${name}-pass`);
    const fail = byId(`${name}-fail`);
    display(input, { status: "pending" });
    pass.disabled = fail.disabled = false;

    function settle(status) {
      pass.disabled = fail.disabled = true;
      display(input, { status });
      if (status === "ready") gate.resolve(input.dataset.value);
      else gate.reject(new Error(input.dataset.failed));
    }

    pass.onclick = () => settle("ready");
    fail.onclick = () => settle("failed");
  }

  enable("event", event);
  enable("notice", notice);
  Promise.all([eventDone, noticeDone]).then(() => {
    start.disabled = false;
  });
}

start.addEventListener("click", startTrial);
