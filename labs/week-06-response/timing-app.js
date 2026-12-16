const controls = Array.from(document.querySelectorAll("[data-mode]"));
const status = document.querySelector("#timing-status");
const eventTitle = document.querySelector("#event-title");
const eventRoom = document.querySelector("#event-room");
const localEvent = { title: "Web Studio", room: "B" };
const sliceCount = 21;
const sliceMs = 30;

function spinFor(milliseconds) {
  const deadline = performance.now() + milliseconds;
  // Artificial work with a short, fixed limit. Used only for this demonstration.
  while (performance.now() < deadline) {
    // Keep this JavaScript task occupied.
  }
}

async function readEvent(mode) {
  if (mode === "network") {
    const response = await fetch("/api/timing-event");
    if (!response.ok) throw new Error(`Event request failed (${response.status})`);
    return response.json();
  }
  if (mode === "continuous") {
    spinFor(sliceCount * sliceMs);
    return localEvent;
  }
  for (let slice = 1; slice <= sliceCount; slice += 1) {
    spinFor(sliceMs);
    if (slice < sliceCount) {
      await new Promise(resolve => setTimeout(resolve, 0));
    }
  }
  return localEvent;
}

function setStatus(phase) {
  status.dataset.phase = phase;
  status.textContent = status.dataset[phase];
}

async function compare(mode) {
  for (const control of controls) control.disabled = true;
  setStatus("running");
  const card = document.getElementById(`result-${mode}`);
  const total = card.querySelector("[data-total]");
  const probe = card.querySelector("[data-probe]");
  total.textContent = probe.textContent = "—";
  eventTitle.textContent = eventRoom.textContent = "—";

  const run = `campus-${mode}`;
  const startName = `${run}-start`;
  const readyName = `${run}-ready`;
  const probeName = `${run}-probe`;
  for (const mark of [startName, readyName, probeName]) performance.clearMarks(mark);
  performance.clearMeasures(run);
  let timer;

  try {
    const start = performance.mark(startName);
    const probeTime = new Promise(resolve => {
      timer = setTimeout(() => resolve(performance.mark(probeName).startTime), 100);
    });

    const event = await readEvent(mode);
    eventTitle.textContent = event.title;
    eventRoom.textContent = event.room;
    performance.mark(readyName);
    const interval = performance.measure(run, startName, readyName);

    total.textContent = `${Math.round(interval.duration)} ms`;
    probe.textContent = `${Math.round((await probeTime) - start.startTime)} ms`;
    setStatus("complete");
  } catch (error) {
    console.error(error);
    setStatus("error");
  } finally {
    clearTimeout(timer);
    for (const control of controls) control.disabled = false;
  }
}

for (const control of controls) {
  control.addEventListener("click", () => compare(control.dataset.mode));
}
