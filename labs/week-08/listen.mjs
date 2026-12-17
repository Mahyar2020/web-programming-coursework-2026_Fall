export function listen(server, defaultPort) {
  const text = process.env.PORT ?? String(defaultPort);
  const port = Number(text);
  if (!/^\d+$/.test(text) || !Number.isInteger(port) || port < 1 || port > 65535) {
    throw new RangeError("PORT must be a whole number from 1 to 65535.");
  }
  server.once("error", (error) => {
    console.error(error.code === "EADDRINUSE" ? `Port ${port} is already in use.` : error.message);
    process.exitCode = 1;
  });
  server.listen(port, "127.0.0.1", () => {
    console.log(`Listening at http://127.0.0.1:${port}/`);
  });
}
