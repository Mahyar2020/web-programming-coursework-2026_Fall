const run = new URLSearchParams({ run: crypto.randomUUID() });
const eventsUrl = `/api/cache-events?${run}`;
const observationUrl = `/api/cache-observation?${run}`;
const publishUrl = `/api/cache-revision?${run}`;
const read = document.querySelector("#read");
const validate = document.querySelector("#validate");
const publish = document.querySelector("#publish");
const status = document.querySelector("#cache-status");

let eventGets = 0;
let revision = 1;

function show(field, value) {
  document.getElementById(field).textContent = value ?? "—";
}

function note(key) {
  status.dataset.phase = key;
  status.textContent = status.dataset[key];
}

async function observeServer() {
  const reply = await fetch(observationUrl);
  if (!reply.ok) throw new Error(`Observation failed (${reply.status})`);
  const observation = await reply.json();
  eventGets = observation.gets;
  revision = observation.revision;
  show("revision", revision === 2 ? "B" : "A");
  show("gets", eventGets);
  show("wire-status", observation.lastStatus);
  show("received-tag", observation.lastTag);
  return observation;
}

async function readEvent(cache) {
  const previousGets = eventGets;
  const reply = await fetch(eventsUrl, { cache });
  if (!reply.ok) throw new Error(`Event request failed (${reply.status})`);
  const event = await reply.json();
  const observation = await observeServer();
  show("room", event.room);
  show("response-status", reply.status);
  show("etag", reply.headers.get("ETag"));
  if (eventGets === previousGets) note("reuse");
  else note(observation.lastStatus === 304 ? "validation" : "download");
}

async function publishRoom() {
  const reply = await fetch(publishUrl, { method: "POST" });
  if (!reply.ok) throw new Error(`Publication failed (${reply.status})`);
  await observeServer();
  note("published");
}

async function act(task) {
  read.disabled = validate.disabled = publish.disabled = true;
  try {
    await task();
  } catch (error) {
    console.error(error);
    note("error");
  } finally {
    read.disabled = false;
    validate.disabled = eventGets === 0;
    publish.disabled = eventGets === 0 || revision === 2;
  }
}

read.addEventListener("click", () => act(() => readEvent("default")));
validate.addEventListener("click", () => act(() => readEvent("no-cache")));
publish.addEventListener("click", () => act(publishRoom));
