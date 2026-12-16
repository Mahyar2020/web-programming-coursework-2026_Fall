export const programme = {
  id: "campus",
  children: [
    {
      id: "engineering",
      children: [
        { id: "robotics", seats: 3 },
        { id: "web", seats: 2 },
      ],
    },
    {
      id: "arts",
      children: [{ id: "orchestra", seats: 0 }],
    },
  ],
};

export const emptyProgramme = { id: "campus", children: [] };

export function countSeats(node, visit = () => {}) {
  visit(node.id);
  if ("seats" in node) return node.seats;

  let total = 0;
  for (const child of node.children) {
    total += countSeats(child, visit);
  }
  return total;
}

export function countSeatsWithStack(root, visit = () => {}) {
  const pending = [root];
  let total = 0;
  while (pending.length > 0) {
    const node = pending.pop();
    visit(node.id);
    if ("seats" in node) {
      total += node.seats;
    } else {
      for (let index = node.children.length - 1; index >= 0; index -= 1) {
        pending.push(node.children[index]);
      }
    }
  }
  return total;
}
