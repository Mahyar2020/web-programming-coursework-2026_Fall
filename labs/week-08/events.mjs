export function validateEvent(value) {
  if (value === null || typeof value !== "object" || Array.isArray(value)) {
    return { errors: { body: "Expected an object with title and room." } };
  }

  const title = typeof value.title === "string" ? value.title.trim() : "";
  const room = typeof value.room === "string" ? value.room.trim() : "";
  const errors = {};

  if (!title.length || [...title].length > 80) errors.title = "Use 1 to 80 characters.";
  if (!room.length || [...room].length > 40) errors.room = "Use 1 to 40 characters.";
  if (Object.keys(errors).length) return { errors };

  return { event: { title, room } };
}
