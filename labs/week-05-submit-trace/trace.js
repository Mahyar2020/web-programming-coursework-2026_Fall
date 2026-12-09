const strings = {
  en: {
    invalid: "Blocked by native validation. No submit event.",
    local: "Handled here. No navigation and no booking.",
    capture: "invalid · captured on #seat-form from #party",
    missing: "valueMissing is true",
    range: "Check the range and the whole-number step",
    nullButton: "no button",
    snapshot: "FormData entries",
  },
  tr: {
    invalid: "Tarayıcı doğrulaması durdurdu. submit olayı yok.",
    local: "İşlem bu sayfada kaldı. Gezinme ve rezervasyon yok.",
    capture: "invalid · #party olayını #seat-form yakaladı",
    missing: "valueMissing değeri true",
    range: "Aralığı ve tam sayı koşulunu kontrol edin",
    nullButton: "düğme yok",
    snapshot: "FormData girdileri",
  },
};
const words = strings[document.documentElement.lang];
const form = document.querySelector("#seat-form");
const check = document.querySelector("#check");
const trace = document.querySelector("#trace");
const outcome = document.querySelector("#outcome");

function record(stage, text) {
  const row = document.createElement("li");
  row.dataset.stage = stage;
  row.textContent = text;
  trace.append(row);
}

function begin(text) {
  trace.replaceChildren();
  record("action", text);
}

function show(kind) {
  outcome.dataset.kind = kind;
  outcome.textContent = words[kind];
}

// The separate check button is still owned by the form. Observe both clicks.
for (const button of [document.querySelector("#preview"), check]) {
  button.addEventListener("click", () => begin(`click · #${button.id}`));
}

// The invalid event does not bubble. Observe it during capture on the form.
form.addEventListener("invalid", (event) => {
  record("invalid", words.capture);
  const detail = event.target.validity.valueMissing ? words.missing : words.range;
  record("validity", detail);
  show("invalid");
}, { capture: true });

form.addEventListener("submit", (event) => {
  const button = event.submitter;
  record("submit", `submit · submitter = ${button ? "#" + button.id : words.nullButton}`);
  event.preventDefault();
  record("cancel", `preventDefault() · defaultPrevented = ${event.defaultPrevented}`);

  const data = button ? new FormData(form, button) : new FormData(form);
  const pairs = Array.from(data, ([name, value]) => `${name}=${value}`);
  record("data", `${words.snapshot} · ${pairs.join(" · ")}`);
  show("local");
});

document.querySelector("#ask").addEventListener("click", () => {
  begin("requestSubmit(check)");
  form.requestSubmit(check);
});

document.querySelector("#ask-no-button").addEventListener("click", () => {
  begin("requestSubmit()");
  form.requestSubmit();
});

// A comparison control for this local experiment, not the application path.
document.querySelector("#direct").addEventListener("click", () => form.submit());

document.querySelector("#script-controls").hidden = false;
