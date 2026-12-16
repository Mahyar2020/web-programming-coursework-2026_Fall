export const registrationRows = ["S-03", "S-01", "S-02", "S-01", "S-05"];
export const completionRows = ["S-01", "S-03", "S-04"];

export function reconcileRoster(registered, completed) {
  const eligible = registered.intersection(completed);
  return {
    eligible,
    pending: registered.difference(completed),
    unregistered: completed.difference(registered),
    eligibleInRegistrationOrder: [...registered].filter(id => eligible.has(id)),
  };
}
