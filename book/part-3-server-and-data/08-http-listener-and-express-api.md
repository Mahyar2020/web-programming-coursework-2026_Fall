# Session 8 - From an HTTP Listener to an Express API

When you pressed **Load events** in Session 6, code in the browser sent a request and waited for a reply. This session begins at the other end of that exchange. You will start the process that accepts the request, decide what it should do, and inspect the reply independently of the page. By the end, Campus Hub will have an Application Programming Interface (API) that can list events and accept new ones.

The first server uses the built-in Hypertext Transfer Protocol (HTTP) module in Node.js. The second uses Express 5, a framework that organizes the same request and response work into routes and middleware. Both run on your computer. The examples build on the HTTP vocabulary of Session 1, the `fetch` examples of Session 6, and the modules and package lockfile of Session 7.

## Learning outcomes

- Identify the server process, its listening address, the browser, and the request that connects them.
- Trace a native Node.js request from method and target to status, headers, and body.
- Design Express routes and arrange middleware in the order required by a request.
- Explain the difference between decoding JavaScript Object Notation (JSON), checking event fields, and deciding whether to create a record.
- Confirm a resource creation with `201 Created`, a `Location` header, and an independent read.
- Match a browser response to a structured log entry, test the API through a real connection, and read a small OpenAPI contract.

# 1. Start a process that can answer

## 1.1 The same language in two environments

Browser JavaScript can read the page's Document Object Model (DOM), listen for a button click, and send network requests. The Node.js process can open a listening socket, read environment settings, and handle messages from many clients over its lifetime. Both execute JavaScript and can import modules. They supply different host features. For example, `document.querySelector` belongs to a page. `node:http` belongs to Node.js. In this lab `public/client.js` runs in the browser and `app.mjs` runs in Node.js. The message crossing the boundary is HTTP. A program written in another language could send the same request.

## 1.2 From the repository to your first response

Open a terminal in the root of your personal coursework checkout. In Visual Studio Code, open the repository folder through **File → Open Folder**, then choose **Terminal → New Terminal**. The terminal is the panel where a prompt waits for a command. On Windows, run `dir package.json` and confirm that `package.json` appears. On macOS or Linux, use `ls package.json`. If you cannot find the file, open the repository folder and check again. Run `node --version` and compare the result with `.nvmrc`. You can start the native example before installing npm dependencies.

```text
npm run serve:week08:native
```

Wait for the following line in the terminal. The shell prompt stays absent while the server runs.

```text
Listening at http://127.0.0.1:8090/
```

Open `http://127.0.0.1:8090/health` in the browser's address bar. Here `127.0.0.1` is the IPv4 loopback address, so the connection stays on your computer. The colon before `8090` introduces the port. `/health` is the path requested from the program on that port. The program is a listener because it waits for incoming connections at a bound address and port. Your browser should display the response below, possibly with additional spacing added by its JSON viewer.

```json
{"service":"campus-hub","status":"ok"}
```

This result proves that the listener handled this request. Later, a readiness check may also need to inspect dependencies such as a database. The startup message shows that the process bound to its address. It cannot tell you whether a route works. Conversely, a returned `404` already proves that some HTTP server answered. In this example the root path `/` returns `404`. Open `/health` to see the successful route.

## 1.3 Process lifetime and configuration

Leave the server terminal open while using the browser. To type another command while the listener runs, open a second terminal using the **+** button in the terminal panel. You can recognize the first terminal by its listening line and the second by its waiting prompt. To stop the server, click in its terminal and press `Ctrl+C`. Reload `/health` and notice the difference between a connection failure and a page that contains an HTTP error response.

The launch files call `listen` in `listen.mjs`. That helper reads the `PORT` environment variable and uses the launch file's default when the variable is absent. A process inherits environment variables when it starts. If you change a value, restart the process and use the newly printed address. `EADDRINUSE` means another listener already occupies the requested address and port. Stop your earlier server if you recognize it, or use a different free port. To choose port 8092 for one test in PowerShell, run these commands, stopping the server with `Ctrl+C` before the final command.

```powershell
$env:PORT = "8092"
npm run serve:week08:native
Remove-Item Env:PORT
```

On macOS or Linux, use `PORT=8092 npm run serve:week08:native` to set the value for that invocation. In either case the success message ends in `:8092/`. The course listener binds to loopback for local work. A hosted service needs its own network, transport, and configuration decisions, which the deployment chapters develop.

# 2. Follow the native HTTP exchange

## 2.1 Read the request and complete the response

Open `labs/week-08/native.mjs`. The function passed to `createServer` is called for each HTTP request the server receives. Node has already interpreted the incoming request line and headers. The request object exposes that information. The response object lets the handler choose a status, set headers, and finish the reply. This is the success portion of the running handler. The path and method checks occur immediately before it.

```js
res.setHeader("Content-Type", "application/json; charset=utf-8");
// For GET or HEAD on /health:
res.statusCode = 200;
res.end(JSON.stringify({ service: "campus-hub", status: "ok" }));
```

The header names the representation and character encoding. `utf-8` identifies the 8-bit Unicode Transformation Format (UTF-8). `JSON.stringify` encodes a JavaScript object as text. `res.end` completes this response. It leaves the server ready to handle another request. For `HEAD`, Node omits the body. This gives you a way to inspect response metadata without retrieving the representation bytes. The lab test uses a real `HEAD` request and checks that the body is empty.

Open Developer Tools with `F12`, or use the browser menu and choose **Developer tools**. If **Network** is hidden, look for the overflow arrow on the tools tab bar. Keep Network open while reloading `/health`. Select the `health` row and inspect **Headers** and **Response**. Use the exact status and media type you observe to connect the source lines above to the browser result.

## 2.2 Method, path, query, and the handler's decision

In `/health?source=lab`, the path is `/health` and the query is `source=lab`. The code uses `URL.parse` with a base address to interpret the usual relative request target, then compares `target.pathname`. Query parameters can refine what an endpoint does, but the query does not become part of the path. A route is the rule that associates a request with the code that handles it. The native server makes the association through ordinary conditionals. It handles `GET /health` and `HEAD /health`. It sends `404` for an unknown path and `405` with `Allow: GET, HEAD` for another method on the known path.

Requests arrive over time, and input/output (I/O) often involves waiting. The underlying request object can deliver body data in chunks. It may take several arrivals before a complete JSON document is available. Short handlers give Node opportunities to serve other ready work while waiting on I/O. An `async` label cannot move a long synchronous loop off the JavaScript thread. Keep synchronous work bounded and use a limit when buffering request bodies. The Express example will give that limit a concrete purpose.

# 3. Organize the same decisions with Express

## 3.1 Install and start the application

Stop the native listener in its terminal. At the same repository root, run `npm ci`, then run `npm run serve:week08`. The lockfile selects the tested Express version and its dependencies. You should see `Listening at http://127.0.0.1:8091/`. Open that address in the browser. For the Turkish interface, add `?lang=tr` after the slash. The dashboard loads the list when it opens. Figure 8.2 shows the expected first result. The process will keep running while you use the dashboard or run a test in the second terminal.

## 3.2 Separate the application from the listener

`serve.mjs` opens the port. `createApp` in `app.mjs` builds the request handler. The distinction lets tests create independent applications and let the operating system select unused ports. Each application begins with a single event and its own in-memory array. A browser refresh requests the current content from the same process. A server restart creates a new array. In Session 9, persistent data will belong to a database.

Express dispatches a request by matching its method and path. `app.get("/api/events", ...)` handles collection reads. `app.post("/api/events", ...)` handles creation. `app.get("/api/events/:id", ...)` captures the path segment `:id` in `req.params.id`. A route parameter identifies an item. An optional query such as `?room=Lab%20201` can request a filtered collection. Note that Express provides a response to `HEAD` through a corresponding `GET` route when an earlier explicit `HEAD` route has not been installed.

Read the collection handler in `app.mjs` and compare its output with Figure 8.2.

```js
app.get("/api/events", (_req, res) => res.json(events));
```

The first argument is the path to match. In the second argument, the underscore in `_req` marks an unused parameter by convention. `res.json(events)` serializes the array, sets the response media type, and completes the reply with the default `200` status. A successful empty collection would be `[]`. Its address still exists. The item handler can return `404` when the requested identifier is absent from the array.

## 3.3 Read middleware in order

A middleware function can examine a request, prepare information for another handler, or send a response. Ordinary middleware calls `next()` to let matching functions later in the stack run. A handler that sends the reply should return or otherwise avoid continuing the route chain. Figure 8.1 traces a valid event submission and three rejection points. The browser sends JSON bytes. The parser turns those bytes into a value. The application validates the value before changing its array.

<!-- figure:server-request-flow -->

The lab first attaches a request identifier and a completion listener for logging. The creation route then checks the media type, decodes a limited body, and calls `validateEvent`. That function requires an object with a title and room. It trims strings, tests the lengths, and copies only the accepted fields into a new object. Assigning a new `id` on the server prevents a supplied `id` in the request body from deciding the identifier. The logger records the route pattern, method, status, elapsed time, and request identifier. It leaves request bodies and query values out of the log.

After successful validation, the creation handler executes these three lines. Compare the new identifier and location with Figure 8.3.

```js
const event = { id: nextId++, ...result.event };
events.push(event);
return res.location(`/api/events/${event.id}`).status(201).json(event);
```

`nextId++` uses the current identifier and then advances the counter. The spread copies the validated `title` and `room`. `events.push` appends the new object, making it available to later reads in this process. `location` sets a header. `status` sets the response code. `json` then writes the representation and ends the response. The return exits the handler. A validation error earlier in the handler returns before any of these lines run, as the result shown in Figure 8.4 helps you verify.

A valid body may still represent an unacceptable event. For example, `{"title":"  ","room":"Lab 110"}` is valid JSON. After trimming, its title is empty. By comparison, `{"title":` cannot be decoded as a complete JSON document. The parser cannot produce a value for the validator in that case. The `2048` limit counts request bytes, while the field lengths count Unicode code points after trimming. An accented letter can occupy more than one byte, and some visible characters span several code points.

## 3.4 Give each failure a useful HTTP response

When a handler throws synchronously or returns a rejected promise, Express 5 can call error middleware. Use the four arguments `(error, req, res, next)` and place that middleware after the routes. If the response headers have already gone out, the error handler passes the problem on with `next(error)`. It cannot replace the earlier status and headers. A missing route reaches the ordinary bottom-of-stack fallback. A deliberate field rejection returns from the creation handler. These two paths can share a response shape with the errors caught by the error middleware.

Table 8.1 connects each observed status to the request decision that produced it. The lab's problem response uses `application/problem+json` and includes a short `code` for the client, a `requestId` for diagnosis and, where relevant, field errors. Unexpected failures receive a generic detail-free `500` response.

**Table 8.1 - HTTP outcomes in the Campus Hub server**

| Status | When Campus Hub uses it | Read this evidence |
| --- | --- | --- |
| 200 OK | The read succeeded. | Body contains the event, list, or health report. |
| 201 Created | One event was accepted and stored. | `Location` identifies the created event. |
| 400 Bad Request | JSON cannot be parsed. | `invalid_json` identifies the parser failure. |
| 404 Not Found | The route or selected event is missing. | Compare `route_not_found` with `event_not_found`. |
| 405 Method Not Allowed | The path is known and the method is unsupported. | `Allow` lists the supported methods. |
| 413 Content Too Large | The submitted body exceeds the byte limit. | `body_too_large` identifies the limit. |
| 415 Unsupported Media Type | The submitted representation or encoding is unsupported. | Inspect the request's media type and encoding. |
| 422 Unprocessable Content | The decoded value fails the event rules. | The `errors` object names the rejected fields. |
| 500 Internal Server Error | An unexpected server error prevents completion. | Correlate the response identifier with the server log. |

# 4. Describe the interface as resources and messages

## 4.1 Reason from the method before choosing a route

A collection address such as `/api/events` identifies the set of events. An item address such as `/api/events/2` identifies one event. This resource vocabulary is part of the Representational State Transfer (REST) approach. The same resource may have different representations. Here the representation is JSON. `GET` is safe because its intended semantics are read-only. It is also idempotent, meaning the intended server effect of multiple identical requests is the same as one. Log entries can still be added, and data may change between reads. The implemented `POST` creates a new event each time a valid request is processed. Submitting twice can create two events. If the reply is lost, the client cannot infer that the write failed. Later chapters teach how to make selected write operations safe to retry.

## 4.2 OpenAPI is an interface description

Open `labs/week-08/openapi.yaml`. Under `paths`, find the `post` operation for `/api/events`. Its `requestBody` describes the input and the `201` response records the body schema and `Location` header. Under `components` the reusable `Event` and `Problem` schemas describe what clients receive. Look up `$ref` as a pointer to one of those definitions. OpenAPI can help build reference pages, client bindings and contract tests. This lab's file describes the application. The actual checks live in Express and `validateEvent`. If a rule changes, update the implementation, its tests, and the contract together.

# 5. Guided laboratory - build an evidence trail

## 5.1 Read and create an event

Start with a fresh Express process on port 8091. With **Network** open, press **List events**. If there are many rows, choose **Fetch/XHR**, the filter for requests made through Fetch or XMLHttpRequest. Choose the new `events` row. Under **Headers**, check **Request Method** and **Status Code**. Under **Response**, find the array's first element. In Figure 8.2 the dashboard has already received `200` and shows the `Web Studio` event. The Network panel gives you the same exchange before the dashboard reformats it.

<!-- media:server-list -->

Now press **Create an event** and select the new `events` row with method `POST`. In **Payload**, find the title and room sent by the browser. In **Response**, find the identifier supplied by the server. Read the **Response Headers** to find `Location`. Figure 8.3 shows `201` and `/api/events/2` for the first creation in a fresh process. Open `http://127.0.0.1:8091/api/events/2` to confirm that address can be read. If you have submitted more than once, use the exact path from your own response.

<!-- media:server-create -->

## 5.2 Show that rejected input leaves the array unchanged

Return to the dashboard. List events and note their identifiers. Press **Submit an empty title**. Read the request and response bodies side by side. The browser sends a string containing spaces. The server strips the spaces and declines the creation. Figure 8.4 shows the field error in a `422` response. List events again. The same identifiers should appear. An error status by itself cannot prove that the server avoided a change. The second read supplies that evidence.

The status line may say `Unprocessable Entity`, while the problem body and current HTTP standard say `Unprocessable Content`. Both labels accompany status `422`. Client code should use the numeric status and, when available, the problem's `code`.

<!-- media:server-invalid -->

In the response headers, copy the value of `X-Request-Id` and find it in the Express terminal. Its log entry contains the route pattern and completed status. The recorded duration is measured on the server through the response's `finish` event. It is not a measurement of browser rendering or confirmation that the client received every byte.

## 5.3 Repeat the observations with tests

In the second terminal, run `npm run test:week08`. The three tests should pass. They open actual listeners on automatically assigned ports, perform requests using Node's `fetch`, assert the HTTP status, headers, and decoded values, and close the listeners afterward. The expected result is three passes and zero failures. In `api.test.mjs`, compare the tests for a broken JSON document and for a JSON string the event validator cannot accept. Trace each expected response to the relevant code. With a valid creation, the test follows `Location`, compares the returned object, and checks that a separate application instance starts with only the fixture.

## 5.4 Extend the read route

On your own branch, add an optional room filter to `GET /api/events`. Keep the existing response when there is no `room` parameter. When the client sends `?room=Lab%20201`, return the events in `Lab 201`. Return an empty array for a valid room name with no matching events. Reject a repeated, blank, or non-string `room` with a `400` problem response. Add tests for these cases and document the query parameter in OpenAPI. The worked laboratory answer gives the algorithm and expected evidence.

# 6. Debug the failure closest to the evidence

If you see a browser connection error, find the startup line and compare both host and port. If you see an HTTP `404`, check the server process that answered and compare the path. If the request reaches the intended route but gets `415`, check the outgoing media type. For `422`, inspect decoded fields and normalization. If the browser receives a reply that it cannot render, compare Network with the panel and inspect the Console for the client error. These are separate points in the exchange. Table 8.1 helps you choose the next observation.

# 7. Exercises

1. You open the native server's `/` and receive `404`. Explain what you can infer about the listener and how to find the working route.
2. Predict the native statuses for `GET /health?source=lab`, `HEAD /health`, and `POST /health`. Explain the difference in bodies.
3. Suppose the Express app registers its bottom-of-stack `404` handler before its routes. Predict the outcome of a request to a valid route and repair the ordering.
4. Classify a valid request with the media type `text/plain`, malformed JSON declared as `application/json`, and valid JSON with a whitespace title. Which stages of the handler run?
5. Compare two identical `GET` requests with two identical valid `POST` requests. Why can Network show success for both submissions while Campus Hub contains an unwanted duplicate?
6. A teammate claims a new event will survive a server restart because they refreshed the browser and still saw it. Design an observation that distinguishes the two lifetimes.
7. An OpenAPI file says `POST /api/events` returns `201`, yet a response test observes `200`. Explain how to locate and repair the discrepancy.

# 8. Worked answers

1. An HTTP server accepted a connection and produced a response. The requested root path is outside the native lab's routes, so `404` is expected. Check the port and visit `/health`. If a different service is listening there, the response body and startup message will help reveal the mismatch.
2. The `GET` returns `200` with health JSON, since the query leaves the path unchanged. `HEAD` also returns `200` with header information and an empty body. `POST` reaches a recognized path with an unsupported method. Its `405` includes `Allow: GET, HEAD` and an error body.
3. The fallback would finish the response before Express reached the valid route. Move the matching routes above it. Place any error handler after the regular middleware and routes. Middleware that merely prepares data calls `next()` instead of ending the response.
4. The `text/plain` request gets `415` at the media type check. With an accepted media type, malformed JSON gets `400` at parsing. The whitespace title passes parsing and then gets `422` at validation. There is no insertion on any of those paths.
5. A `GET` asks for a representation. The `POST` handler performs a fresh creation each time and assigns a new identifier on each accepted request. Two `201` responses with different `Location` values prove that both requests were applied. A human operator or a legitimate retry can cause this; a disabled button only addresses part of the issue.
6. Record the identifier in the first `201` response and read it after refreshing the page. Then stop and restart the Express process and read it again. It returns `404` after restart provided nothing has recreated the event. The browser was requesting state held by the process. Refreshing the browser did not replace the process.
7. Inspect the actual POST request and selected route, then check where the handler completes its response. If creation is the intended operation and the event is actually stored, set `201`, include the item location, and use the test to verify both. If the operation's contract has changed, make the intended semantics explicit and bring the implementation, contract, and tests into agreement.

## Worked laboratory answer - room filter

At the beginning of the collection handler, read `req.query.room`. If it is absent, send the original array. If its type is not string or `room.trim()` is empty, send `problem(res, 400, "Bad Request", "invalid_room")` and return. Otherwise send the result of `events.filter((event) => event.room === room.trim())`. Express decodes `Lab%20201` to `Lab 201` before the comparison. Keep the comparison case-sensitive. The original fixture matches `?room=Lab%20201`, `?room=Lab%20999` returns `[]`, and `?room=A&room=B` returns `400` because the parsed value is an array. In OpenAPI, add a non-required query parameter named `room` to the collection's GET operation, describe trimming and the exact match, and add the `400` response. Each automated test should set up its own initial data so no result depends on a previous run.

# 9. Retrieval quiz

1. Which component can match `POST /api/events` to the creation function? A. The browser's address bar. B. The Express router. C. The npm lockfile.
2. Which response identifies a newly created event? A. `200` with an `Allow` header. B. `405` with a list. C. `201` with `Location`.
3. The server receives valid JSON with an empty title. Which description fits? A. Its parser can succeed and its field validator can reject. B. Its parser must throw. C. The title changes the port.
4. What is the benefit of a request identifier? A. It grants access. B. It links a response to the relevant log entry. C. It prevents a second event from being created.

## Quiz answers and explanations

1. **B.** Express uses the request method and path to select a handler. The browser supplies a request, and the lockfile pins dependency versions.
2. **C.** The `201` status reports creation, and `Location` gives the item address. `Allow` describes permitted methods. `405` rejects the requested method.
3. **A.** JSON syntax permits an empty string. Campus Hub's rule requires a nonempty title. The port belongs to the connection address.
4. **B.** Both sides can refer to the same exchange by its identifier. Authorization rules and duplicate-write handling require their own application logic.

# 10. Summary, glossary, and teaching notes

The server flow begins when a process binds to a network address. HTTP messages carry the method, target, headers, and optional body. Code interprets the request, decides whether to read or change application state, and returns a response. Table 8.2 names the key responsibilities. In this lab the final responsibility is held by a process-local array. The next session moves event data to a persistent relational store.

**Table 8.2 - Terms for tracing a server request**

| Term | Meaning in this session |
| --- | --- |
| Listener | A running program accepting connections on the configured address and port. |
| Route | A rule for selecting request handling by method and path. |
| Middleware | A function in the ordered request-handling chain. |
| Parser | Code that attempts to decode bytes into a value. |
| Validator | Code that checks the decoded value against domain rules. |
| Representation | The message content expressing the current or proposed resource state. |
| Request identifier | A value carried in logs and the response to correlate evidence. |

## Instructor guide

Budget a pass through the native listener before installing Express. Ask students to predict what changes when they replace the path while leaving the address and port alone. For the dashboard, pause after the first `201` and ask half the room to check the stored record with a read while the other half matches the request identifier in the log. Then show the `422` and ask for evidence that nothing was added. Students can use the response panel and terminal tests when the graphical Network panel is hard to operate. Assess by asking for the request method and path, response status and headers, and one corroborating result showing the effect on state.

## Standards and further study

Technical review on 17 December 2026. The course lockfile and `.nvmrc` record the tested Express and Node.js versions.

- [Node.js HTTP documentation](https://nodejs.org/api/http.html) describes the native request and response objects and the server lifecycle.
- [Node.js guidance on the event loop](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop) explains why implementation work per request should stay bounded.
- [Express routing](https://expressjs.com/en/guide/routing/) and [Express error handling](https://expressjs.com/en/guide/error-handling/) document route matching and the error-handler chain.
- [Request for Comments 9110](https://www.rfc-editor.org/rfc/rfc9110.html) defines method semantics, statuses, and the `Location` and `Allow` headers. [Request for Comments 9457](https://www.rfc-editor.org/rfc/rfc9457.html) defines the problem response format.
- [OpenAPI 3.1.2](https://spec.openapis.org/oas/v3.1.2.html) explains operation descriptions, parameters, schemas, and reusable components.
- [University of Helsinki Full Stack Open, Part 3](https://fullstackopen.com/en/part3/node_js_and_express/) offers follow-up exercises on connecting a resource-oriented Express service to a frontend. [Harvard CS50 Web, Week 3](https://cs50.harvard.edu/web/weeks/3/) offers a framework comparison through Django's server-side routes and views.
