export function handlersWithVar(events) {
  const handlers = [];
  for (var index = 0; index < events.length; index += 1) {
    handlers.push(() => ({ key: index, event: events[index] }));
  }
  return handlers;
}

export function handlersWithLet(events) {
  const handlers = [];
  for (let index = 0; index < events.length; index += 1) {
    handlers.push(() => ({ key: index, event: events[index] }));
  }
  return handlers;
}

export function handlersWithId(events) {
  return events.map(({ id }) => () => ({
    key: id,
    event: events.find(event => event.id === id),
  }));
}
