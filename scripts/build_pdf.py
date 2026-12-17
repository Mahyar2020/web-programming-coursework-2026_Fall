"""Build the current student-book PDF from Markdown and tested source files."""

from __future__ import annotations

import html
import math
import os
import re
from datetime import date
from pathlib import Path
from typing import Iterable

from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Flowable,
    Frame,
    HRFlowable,
    Image as RLImage,
    KeepTogether,
    ListFlowable,
    ListItem,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

from pdf_distribution import refresh_distribution_copy


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output" / "pdf" / "web-programming-from-platform-to-production-foundations-edition-revised-v21.pdf"
CHAPTERS = sorted((ROOT / "book").glob("part-*/*.md"))
SOLUTION_FILES = sorted(path for path in (ROOT / "labs" / "solutions").glob("week-*/*") if path.is_file())
COVER_ART = ROOT / "assets" / "images" / "cover-web-programming.png"
WEB_REQUEST_ART = ROOT / "assets" / "images" / "web-request-journey-illustration-labeled.png"
AUTHOR_PHOTO = ROOT / "assets" / "images" / "author-mahyar-teymournezhad.jpg"
MEDIA_FIGURES = {
    "development-workstation-evidence-loop": (
        ROOT / "assets" / "images" / "development-workstation-evidence-loop-v1.png",
        "Figure 0.2. The course workstation keeps editing, command execution, the Node.js runtime, local serving, browser inspection, automated testing, and Git history as distinct but cooperating responsibilities.",
    ),
    "repository-first-workflow": (
        ROOT / "assets" / "images" / "repository-first-workflow-v1.png",
        "Figure 0.5. A repository-first workflow begins with a private remote repository, creates one local project folder by cloning, and deliberately returns committed work with push.",
    ),
    "web-request-journey": (
        WEB_REQUEST_ART,
        "Figure 1.2. A browser request crosses local and interconnected networks to reach a web service; the response returns through the network and is rendered by the browser.",
    ),
    "client-server-software-roles": (
        ROOT / "assets" / "images" / "client-server-software-roles-v1.png",
        "Figure 1.3. Client and server are roles within an exchange: an application server answers the browser, then acts as a client when it requests data from a database server.",
    ),
    "html-css-javascript-jobs": (
        ROOT / "assets" / "images" / "html-css-javascript-jobs-labeled.png",
        "Figure 1.4. HTML supplies document meaning and structure; CSS controls presentation; JavaScript can respond to events and update state.",
    ),
    "website-webapp-api": (
        ROOT / "assets" / "images" / "website-webapp-api-comparison-labeled.png",
        "Figure 1.5. A content-oriented website, an interactive web application, and an API emphasize different interfaces while sharing Web infrastructure.",
    ),
    "browser-request-across-networks": (
        ROOT / "assets" / "images" / "browser-request-across-networks-labeled.png",
        "Figure 1.8. A request crosses a local network, independently operated transit networks, and a data-center network; the response returns across interconnected routes.",
    ),
    "protocol-cooperation-across-network": (
        ROOT / "assets" / "images" / "protocol-cooperation-across-network.png",
        "Figure 1.10. An HTTPS exchange combines application, security, transport, network, and link responsibilities while routers forward packets hop by hop.",
    ),
    "dns-name-resolution-ipv4": (
        ROOT / "assets" / "images" / "dns-name-resolution-ipv4.png",
        "Figure 1.11. DNS resolution follows a hierarchy to obtain a typed answer; an IPv4 address contains four eight-bit octets written in dotted-decimal notation.",
    ),
    "local-and-public-server-deployment": (
        ROOT / "assets" / "images" / "local-and-public-server-deployment-v1.png",
        "Figure 1.14. Local development keeps the browser and development server on one computer, whereas public deployment combines a separate DNS lookup with an HTTPS path through Internet routers, a gateway, an application server, and protected data storage.",
    ),
    "week-01-browser-output": (
        ROOT / "assets" / "images" / "week-01-browser-output.png",
        "Figure 1.17. The browser's default rendering of the complete Week 1 HTML example makes the document hierarchy visible before CSS is added.",
    ),
    "semantic-accessibility": (
        ROOT / "assets" / "images" / "semantic-accessibility-illustration.png",
        "Figure 2.3. One semantic document can support visual browsing, keyboard operation, assistive technology, and different viewport sizes.",
    ),
    "week-02-form-output": (
        ROOT / "assets" / "images" / "week-02-form-output.png",
        "Figure 2.6. The browser output of the complete semantic form example shows visible labels, native controls, grouped choices, help text, and a submit button.",
    ),
    "accessibility-combined-evidence": (
        ROOT / "assets" / "images" / "accessibility-combined-evidence-v1.png",
        "Figure 2.8. Accessibility judgments combine automated, keyboard, zoom and reflow, accessibility-tree, assistive-technology, and user-task evidence; no single test proves accessibility.",
    ),
    "responsive-layout": (
        ROOT / "assets" / "images" / "responsive-layout-illustration.png",
        "Figure 3.9. Responsive design preserves content and reading order while the layout adapts to the available viewport.",
    ),
    "week-03-output-desktop": (
        ROOT / "assets" / "images" / "week-03-responsive-output-desktop.png",
        "Figure 3.10. At a wide viewport, the completed CSS example presents the filter and event cards with space for enhanced component layout.",
    ),
    "week-03-output-narrow": (
        ROOT / "assets" / "images" / "week-03-responsive-output-narrow.png",
        "Figure 3.11. At a narrow viewport, the same HTML and CSS reflow the filter and event cards into one readable column.",
    ),
    "week-04-browser-output": (
        ROOT / "assets" / "images" / "week-04-browser-output.png",
        "Figure 4.17. The tested JavaScript module transforms three event objects into visible availability summaries in the browser.",
    ),
    "week-04-hello-browser": (
        ROOT / "assets" / "images" / "week-04-hello-browser.png",
        "Figure 4.21. The first browser program ran and replaced the heading in the greeting document.",
    ),
    "week-04-state-workshop": (
        ROOT / "assets" / "images" / "week-04-state-en.png",
        "Figure 4.23. The workshop shows which room is shared, which events a generator visits, and which bytes remain independent.",
    ),
    "week-04-schedule-workshop": (
        ROOT / "assets" / "images" / "week-04-schedule-en.png",
        "Figure 4.25. The browser shows the original event title and two local readings of the same stored instant.",
    ),
    "week-04-import-workshop": (
        ROOT / "assets" / "images" / "week-04-import-en.png",
        "Figure 4.27. The browser shows a successful import, a parse failure, and a field error. Both failures preserve the last accepted event IDs.",
    ),
    "week-04-room-workshop": (
        ROOT / "assets" / "images" / "week-04-rooms-en.png",
        "Figure 4.29. The browser shows the selected room, the candidates from a note, and three successive results from one global expression.",
    ),
    "week-04-module-workshop": (
        ROOT / "assets" / "images" / "week-04-modules-en.png",
        "Figure 4.31. After one reservation, the live reads show one seat and the opening count shows two.",
    ),
    "week-04-tree-workshop": (
        ROOT / "assets" / "images" / "week-04-tree-en.png",
        "Figure 4.33. The browser shows the nested programme and the same visit order and seat total for both algorithms.",
    ),
    "week-04-price-workshop": (
        ROOT / "assets" / "images" / "week-04-price-en.png",
        "Figure 4.35. The browser shows the integer ticket total in kuruş and formats it for two locales.",
    ),
    "week-04-ledger-workshop": (
        ROOT / "assets" / "images" / "week-04-ledger-en.png",
        "Figure 4.37. After two seats are reserved, the live ledger has three registrations and the opening record has one.",
    ),
    "week-04-ranking-workshop": (
        ROOT / "assets" / "images" / "week-04-ranking-en.png",
        "Figure 4.39. The seat-only ranking keeps B before A. The identifier tie-breaker places A ahead of B.",
    ),
    "week-04-roster-workshop": (
        ROOT / "assets" / "images" / "week-04-roster-en.png",
        "Figure 4.41. The browser shows unique registrations, both differences, and the eligible participants in registration order.",
    ),
    "week-04-preview-workshop": (
        ROOT / "assets" / "images" / "week-04-preview-error-en.png",
        "Figure 4.43. A failed preview keeps both error names visible in the lab and clears the busy flag.",
    ),
    "week-04-deadline-workshop": (
        ROOT / "assets" / "images" / "week-04-deadline-en.png",
        "Figure 4.45. The faulty comparison passes the two neighboring cases and fails at the deadline.",
    ),
    "week-04-handler-workshop": (
        ROOT / "assets" / "images" / "week-04-handler-en.png",
        "Figure 4.47. After reversal, the stored position selects a different record and the identifier still finds Robotics Night.",
    ),
    "week-04-cache-workshop": (
        ROOT / "assets" / "images" / "week-04-cache-en.png",
        "Figure 4.49. After the in-place edit, the cached count is 3 and the current record has 2 seats left.",
    ),
    "week-04-grouping-workshop": (
        ROOT / "assets" / "images" / "week-04-grouping-en.png",
        "Figure 4.51. Copying the room creates a third reference group. The code groups and their registration totals stay the same.",
    ),
    "week-04-lookup-workshop": (
        ROOT / "assets" / "images" / "week-04-lookup-en.png",
        "Figure 4.53. The schedule keeps Design Studio visible even though ART-201 is missing from the room directory.",
    ),
    "week-04-transition-workshop": (
        ROOT / "assets" / "images" / "week-04-transition-en.png",
        "Figure 4.55. The two local readings show 01:30 with different offsets. Their UTC timestamps are 60 minutes apart.",
    ),
    "week-04-edit-workshop": (
        ROOT / "assets" / "images" / "week-04-edit-en.png",
        "Figure 4.57. A valid edit replaces three seats with zero and clears the note by storing null.",
    ),
    "week-04-length-workshop": (
        ROOT / "assets" / "images" / "week-04-length-en.png",
        "Figure 4.59. A three-grapheme preview preserves three whole symbols. A three-unit cut leaves a partial code point.",
    ),
    "week-04-replacement-workshop": (
        ROOT / "assets" / "images" / "week-04-replacement-en.png",
        "Figure 4.61. The string replacements expand the match token. The callback inserts the entered characters directly.",
    ),
    "week-04-module-order-workshop": (
        ROOT / "assets" / "images" / "week-04-module-order-en.png",
        "Figure 4.63. The early read fails. The later call and the shared dependency each produce three seats left.",
    ),
    "week-04-language-evidence": (
        ROOT / "assets" / "images" / "week-04-language-evidence.png",
        "Figure 4.11. One tested browser page makes loop traces, function return shapes, and array manipulation results visible for comparison.",
    ),
    "week-05-browser-output": (
        ROOT / "assets" / "images" / "week-05-browser-output.png",
        "Figure 5.8. The completed Campus Hub event explorer exposes labeled filters, a polite result status, rendered event cards, availability, and saved-state controls.",
    ),
    "submit-trace-blocked": (
        ROOT / "assets" / "images" / "week-05-submit-blocked-en.png",
        "Figure 5.12. The blank field produces an invalid event that the form captures. No submit event occurs.",
    ),
    "submit-trace-handled": (
        ROOT / "assets" / "images" / "week-05-submit-handled-en.png",
        "Figure 5.13. The form receives a submit event with the check button as submitter. The handler cancels navigation and shows the two entries.",
    ),
    "focus-restored": (
        ROOT / "assets" / "images" / "week-05-focus-restored-en.png",
        "Figure 5.15. The keyboard focus outline marks the new button for Robotics Night. Both readings show the same event identifier.",
    ),
    "focus-filtered": (
        ROOT / "assets" / "images" / "week-05-focus-filtered-en.png",
        "Figure 5.16. The saved card leaves the unsaved list. The focus outline and the evidence panel identify the filter as the next control.",
    ),
    "form-reset-early": (
        ROOT / "assets" / "images" / "week-05-reset-early-en.png",
        "Figure 5.18. The fields return to Campus and open seats only. The result still shows Web Workshop because its filters were read inside the reset listener.",
    ),
    "form-reset-synced": (
        ROOT / "assets" / "images" / "week-05-reset-synced-en.png",
        "Figure 5.19. The renderer reads the restored fields after the call. Campus Robotics matches both applied filters.",
    ),
    "week-06-browser-output": (
        ROOT / "assets" / "images" / "week-06-browser-output.png",
        "Figure 6.12. The completed asynchronous Campus Hub shows an explicit ready state, fetched event cards, availability, saved state, and a reload control.",
    ),
    "storage-tabs-overwritten": (
        ROOT / "assets" / "images" / "week-06-storage-overwritten-en.png",
        "Figure 6.15. Tab A receives the replacement of [\"robotics\"] with [\"web\"] after Tab B writes from its older snapshot.",
    ),
    "storage-tabs-fresh": (
        ROOT / "assets" / "images" / "week-06-storage-fresh-en.png",
        "Figure 6.16. When Tab B reads after Tab A has saved, its write includes both identifiers. Tab A receives the combined list.",
    ),
    "retry-workshop-recovered": (
        ROOT / "assets" / "images" / "week-06-retry-recovered-en.png",
        "Figure 6.18. The first GET returns 503 and Retry-After: 3. The client waits 3000 milliseconds, then validates the event from the second response.",
    ),
    "retry-workshop-canceled": (
        ROOT / "assets" / "images" / "week-06-retry-canceled-en.png",
        "Figure 6.19. Cancellation stops the scheduled wait. The trace ends after the first GET without sending a second request.",
    ),
    "ownership-overwritten": (
        ROOT / "assets" / "images" / "week-06-ownership-overwritten-en.png",
        "Figure 6.21. Without an ownership check, A finishes last and replaces Web Studio with Robotics Night.",
    ),
    "ownership-premature": (
        ROOT / "assets" / "images" / "week-06-ownership-premature-en.png",
        "Figure 6.22. A's result is ignored, but its cleanup clears aria-busy while B is still pending.",
    ),
    "ownership-protected": (
        ROOT / "assets" / "images" / "week-06-ownership-protected-en.png",
        "Figure 6.23. Full protection keeps B busy while its body is pending. A's earlier error and cleanup leave the view alone.",
    ),
    "ndjson-pending": (
        ROOT / "assets" / "images" / "week-06-stream-pending-en.png",
        "Figure 6.25. Web Studio is visible while the decoded prefix of the second record waits for its newline.",
    ),
    "ndjson-complete": (
        ROOT / "assets" / "images" / "week-06-stream-complete-en.png",
        "Figure 6.26. All three records have passed validation. The stream is complete and the decoded-text buffer is empty.",
    ),
    "ndjson-unterminated": (
        ROOT / "assets" / "images" / "week-06-stream-unterminated-en.png",
        "Figure 6.27. When the final object has no terminating newline, it stays unpublished and the list is labeled partial.",
    ),
    "concurrency-queued": (
        ROOT / "assets" / "images" / "week-06-concurrency-queued-en.png",
        "Figure 6.29. A and B occupy the two active slots. C and D remain queued while both response bodies are held.",
    ),
    "concurrency-replaced": (
        ROOT / "assets" / "images" / "week-06-concurrency-replaced-en.png",
        "Figure 6.30. B's failure frees a slot for C. A remains active, and D is still waiting.",
    ),
    "concurrency-settled": (
        ROOT / "assets" / "images" / "week-06-concurrency-settled-en.png",
        "Figure 6.31. The jobs settled in the order B, C, A, D. The table retains the input order A, B, C, D and the peak remains two.",
    ),
    "pagination-stopped": (
        ROOT / "assets" / "images" / "week-06-pagination-stopped-en.png",
        "Figure 6.33. The three-event preview uses two page requests. The trace records the iterator closing after the early break.",
    ),
    "pagination-complete": (
        ROOT / "assets" / "images" / "week-06-pagination-complete-en.png",
        "Figure 6.34. Reading all events uses three requests. The third page yields Data Clinic and returns a null continuation.",
    ),
    "pagination-repeated": (
        ROOT / "assets" / "images" / "week-06-pagination-repeated-en.png",
        "Figure 6.35. The second page repeats its request cursor. The iterator reports a partial list and stops after two requests.",
    ),
    "cache-fresh": (
        ROOT / "assets" / "images" / "week-06-cache-fresh-en.png",
        "Figure 6.37. The second read uses the stored room A. Fetch receives 200 while the event GET count stays at one.",
    ),
    "cache-validated": (
        ROOT / "assets" / "images" / "week-06-cache-validated-en.png",
        "Figure 6.38. The server records a conditional GET and 304. Fetch delivers the stored 200 response with room A.",
    ),
    "cache-updated": (
        ROOT / "assets" / "images" / "week-06-cache-updated-en.png",
        "Figure 6.39. The old tag accompanies the third GET. The server replies 200 with room B and a new tag.",
    ),
    "timing-blocked": (
        ROOT / "assets" / "images" / "week-06-timing-blocked-en.png",
        "Figure 6.41. The event is ready near 630 ms. The probe scheduled with a 100 ms delay runs after the main-thread work ends.",
    ),
    "timing-comparison": (
        ROOT / "assets" / "images" / "week-06-timing-comparison-en.png",
        "Figure 6.42. The network and sliced trials let the probe run well before the event is ready. The continuous task delays the probe until completion.",
    ),
    "panel-event-first": (
        ROOT / "assets" / "images" / "week-06-panel-event-first-en.png",
        "Figure 6.44. The event has arrived. The visitor sees Web Studio while the optional notice is still pending.",
    ),
    "panel-notice-failed": (
        ROOT / "assets" / "images" / "week-06-panel-notice-failed-en.png",
        "Figure 6.45. The optional notice rejects after the event succeeds. The local notice error leaves the event visible.",
    ),
    "panel-notice-first": (
        ROOT / "assets" / "images" / "week-06-panel-notice-first-en.png",
        "Figure 6.46. The notice has arrived first. Its input is fulfilled while the visitor view keeps it hidden.",
    ),
    "clinic-redirect": (
        ROOT / "assets" / "images" / "week-06-clinic-redirect-en.png",
        "Figure 6.48. The original event path leads to a different path. The final 200 response is HTML, and the reader skips JSON decoding.",
    ),
    "clinic-fallback": (
        ROOT / "assets" / "images" / "week-06-clinic-fallback-en.png",
        "Figure 6.49. The original path itself returns HTML with status 200. The media check stops the reader before decoding.",
    ),
    "clinic-shape": (
        ROOT / "assets" / "images" / "week-06-clinic-shape-en.png",
        "Figure 6.50. JSON decoding completes. The event reader then rejects the response because a required field is missing.",
    ),
    "clinic-empty": (
        ROOT / "assets" / "images" / "week-06-clinic-empty-en.png",
        "Figure 6.51. A valid events array with zero records passes the checks and produces an empty state.",
    ),
    "week-07-browser-output": (
        ROOT / "assets" / "images" / "week-07-browser-output.png",
        "Figure 7.10. The tested TypeScript Campus Hub displays validated events, typed category filtering, remaining-seat calculations, and an explicit ready state.",
    ),
    "week-07-concepts-output": (
        ROOT / "assets" / "images" / "week-07-concepts-output.png",
        "Figure 7.11. The tested concept-evidence page makes live bindings, literal configuration, generic relationships, exhaustive states, and both accepted and rejected runtime data visible.",
    ),
    "chapter-07-module-workshop": (
        ROOT / "assets" / "images" / "chapter-07-module-workshop-illustration-v1.png",
        "Figure 7.12. A modular web project moves through cooperating workstations: browser loading, static checking, runtime validation, automated tests, package review, and production building.",
    ),
    "chapter-07-two-safety-gates": (
        ROOT / "assets" / "images" / "chapter-07-two-safety-gates-illustration-v1.png",
        "Figure 7.13. Static TypeScript checking and runtime data validation are consecutive safety gates that catch different classes of defect.",
    ),
    "form-receipt": (
        ROOT / "assets" / "images" / "week-02-form-receipt-en.png",
        "Figure 2.9. The native GET form and the server receipt show which controls contributed entries, including both topic values.",
    ),
    "form-correction": (
        ROOT / "assets" / "images" / "week-02-form-correction-en.png",
        "Figure 2.10. The POST response returns a linked error summary and preserves the submitted choices.",
    ),
    "layout-context-wide": (
        ROOT / "assets" / "images" / "week-03-layout-wide-en.png",
        "Figure 3.14. At 1140 CSS pixels the sidebar card stacks and the main card spreads across two columns. The repaired probe wraps the full registration reference.",
    ),
    "layout-context-narrow": (
        ROOT / "assets" / "images" / "week-03-layout-narrow-en.png",
        "Figure 3.15. The two card frames at a viewport width of 320 CSS pixels. Both frames and their card contents now stack.",
    ),
    "seat-check-workshop": (
        ROOT / "assets" / "images" / "week-04-seat-check-en.png",
        "Figure 4.18. Eight seat requests show the difference between numeric conversion and a decision that checks spelling, precision, range, and availability.",
    ),
    "http-journey": (
        ROOT / "assets" / "images" / "week-01-http-journey-en.png",
        "Figure 1.19. The running HTTP lab contrasts the browser address with a data request target and displays its 200, 304, and 404 responses.",
    ),
    "orientation-check": (
        ROOT / "assets" / "images" / "orientation-check-en.png",
        "Figure 0.10. The browser displays the orientation marker and the three labeled stages from source file to local server to page.",
    ),
    "clinic-ready": (
        ROOT / "assets" / "images" / "clinic-ready-en.png",
        "Figure C.1. The running Campus Hub clinic keeps both events with at least two seats.",
    ),
    "clinic-narrow": (
        ROOT / "assets" / "images" / "clinic-narrow-en.png",
        "Figure C.2. At a narrow viewport the clinic preserves reading order while the cards stack.",
    ),
    "clinic-error": (
        ROOT / "assets" / "images" / "clinic-error-en.png",
        "Figure C.3. The built-in missing-file exercise leaves the interface available for recovery.",
    ),
    "native-module-preview": (
        ROOT / "assets" / "images" / "week-07-native-preview-en.png",
        "Figure 7.16. The second import returns five available seats and adds zero new marks. The tab's log still contains one evaluation of preview.js.",
    ),
    "native-module-missing": (
        ROOT / "assets" / "images" / "week-07-native-missing-en.png",
        "Figure 7.17. The missing dependency stops module loading. The importing module leaves no evaluation mark.",
    ),
    "native-module-media": (
        ROOT / "assets" / "images" / "week-07-native-media-en.png",
        "Figure 7.18. The browser rejects the plain-text response before evaluating it. The evaluation log gains no entry.",
    ),
    "native-module-linking": (
        ROOT / "assets" / "images" / "week-07-native-linking-en.png",
        "Figure 7.19. The browser reports the missing export remainingSeats. Linking fails before the entry module records evaluation.",
    ),
    "native-module-evaluation": (
        ROOT / "assets" / "images" / "week-07-native-evaluation-en.png",
        "Figure 7.20. The runtime-error module adds a mark and then throws a range error. The import rejects after evaluation begins.",
    ),
    "checked-js-source": (
        ROOT / "assets" / "images" / "week-07-checked-source-en.png",
        "Figure 7.22. The checked application runs its JavaScript source in the browser. The object literal gives five available seats.",
    ),
    "checked-js-json": (
        ROOT / "assets" / "images" / "week-07-checked-json-en.png",
        "Figure 7.23. The browser reads numeric JSON. Field validation and the seat-count rule both pass, yielding five seats.",
    ),
    "checked-js-field": (
        ROOT / "assets" / "images" / "week-07-checked-field-en.png",
        "Figure 7.24. The JSON parses, but the registered field is a string. The runtime reader rejects the field before calculation.",
    ),
    "checked-js-range": (
        ROOT / "assets" / "images" / "week-07-checked-range-en.png",
        "Figure 7.25. Both fields are numbers. The model rejects the record because registrations exceed capacity.",
    ),
    "deployment-module-missing": (
        ROOT / "assets" / "images" / "week-07-deploy-module-missing-en.png",
        "Figure 7.27. The document loads on port 8088. The missing entry module leaves both data buttons disabled.",
    ),
    "deployment-data-missing": (
        ROOT / "assets" / "images" / "week-07-deploy-data-missing-en.png",
        "Figure 7.28. On port 8089 the module runs. The root-relative data request still returns 404.",
    ),
    "deployment-data-ready": (
        ROOT / "assets" / "images" / "week-07-deploy-data-ready-en.png",
        "Figure 7.29. The build-base handler requests the JSON beneath /campus/. The server returns 200 and the event title appears.",
    ),
    "server-list": (
        ROOT / "assets" / "images" / "week-08-list-en.png",
        "Figure 8.2. The browser receives 200 and displays the initial event in the collection.",
    ),
    "server-create": (
        ROOT / "assets" / "images" / "week-08-create-en.png",
        "Figure 8.3. The server returns 201 and the Location of the new event.",
    ),
    "server-invalid": (
        ROOT / "assets" / "images" / "week-08-invalid-en.png",
        "Figure 8.4. The submitted JSON is readable. The empty title produces a field error and a 422 response.",
    ),
    "week-07-production-output": (
        ROOT / "assets" / "images" / "week-07-production-output.png",
        "Figure 7.14. Campus Hub running from the production directory. The three event cards show that the built application fetched, validated, and rendered its JSON fixture.",
    ),
}
MEDIA_MAX_HEIGHT_MM = {
    "form-receipt": 96,
    "form-correction": 102,
    "layout-context-wide": 94,
    "layout-context-narrow": 106,
    "seat-check-workshop": 105,
    "submit-trace-blocked": 96,
    "submit-trace-handled": 96,
    "focus-restored": 88,
    "focus-filtered": 88,
    "form-reset-early": 88,
    "form-reset-synced": 88,
    "storage-tabs-overwritten": 88,
    "storage-tabs-fresh": 88,
    "retry-workshop-recovered": 90,
    "retry-workshop-canceled": 90,
    "ownership-overwritten": 97,
    "ownership-premature": 97,
    "ownership-protected": 97,
    "ndjson-pending": 90,
    "ndjson-complete": 90,
    "ndjson-unterminated": 90,
    "concurrency-queued": 91,
    "concurrency-replaced": 91,
    "concurrency-settled": 91,
    "pagination-stopped": 91,
    "pagination-complete": 91,
    "cache-fresh": 87,
    "timing-blocked": 96,
    "panel-event-first": 90,
    "clinic-redirect": 86,
    "clinic-fallback": 86,
    "clinic-shape": 86,
    "clinic-empty": 86,
    "panel-notice-failed": 90,
    "panel-notice-first": 90,
    "timing-comparison": 96,
    "cache-validated": 87,
    "cache-updated": 87,
    "pagination-repeated": 91,
    "http-journey": 90,
    "orientation-check": 88,
    "clinic-ready": 90,
    "clinic-narrow": 118,
    "clinic-error": 90,
    "development-workstation-evidence-loop": 100,
    "repository-first-workflow": 92,
    "client-server-software-roles": 82,
    "website-webapp-api": 85,
    "local-and-public-server-deployment": 92,
    "accessibility-combined-evidence": 96,
    "week-03-output-desktop": 90,
    "week-03-output-narrow": 105,
    "week-04-language-evidence": 105,
    "week-07-concepts-output": 112,
    "chapter-07-module-workshop": 92,
    "chapter-07-two-safety-gates": 92,
    "week-07-production-output": 105,
    "deployment-module-missing": 82,
    "deployment-data-missing": 82,
    "deployment-data-ready": 82,
    "checked-js-source": 80,
    "checked-js-json": 80,
    "checked-js-field": 80,
    "checked-js-range": 80,
    "native-module-preview": 85,
    "native-module-missing": 85,
    "native-module-media": 85,
    "native-module-linking": 85,
    "native-module-evaluation": 85,
}

TURKISH_MEDIA_CAPTIONS = {
    "week-04-hello-browser": "Şekil 4.21. İlk tarayıcı programı çalıştı ve selamlama belgesindeki başlığı değiştirdi.",
    "week-04-state-workshop": "Şekil 4.23. Atölye ortak odayı, üretecin ziyaret ettiği etkinlikleri ve bağımsız kalan baytları gösterir.",
    "week-04-schedule-workshop": "Şekil 4.25. Tarayıcı, özgün etkinlik başlığını ve aynı anın iki saat dilimindeki gösterimini sunar.",
    "week-04-import-workshop": "Şekil 4.27. Tarayıcı başarılı aktarımı, ayrıştırma hatasını ve alan hatasını gösterir. İki hata da son kabul edilen kimlikleri korur.",
    "week-04-room-workshop": "Şekil 4.29. Tarayıcı seçilen dersliği, nottaki adayları ve aynı genel desenle yapılan üç çağrının sonuçlarını gösterir.",
    "week-04-module-workshop": "Şekil 4.31. Bir yer ayrıldıktan sonra canlı okumalar bir, başlangıç sayısı iki yer gösterir.",
    "week-04-tree-workshop": "Şekil 4.33. Tarayıcı, iç içe programı ve iki algoritmanın aynı ziyaret sırasıyla bulduğu yer toplamını gösterir.",
    "week-04-price-workshop": "Şekil 4.35. Tarayıcı, bilet toplamını kuruş cinsinden gösterir ve iki yerel ayara göre biçimlendirir.",
    "week-04-ledger-workshop": "Şekil 4.37. İki yer ayrıldığında güncel defterde üç, başlangıç kaydında bir kayıt vardır.",
    "week-04-ranking-workshop": "Şekil 4.39. Yalnızca boş yere göre sıralama B'yi A'nın önünde tutar. Kimlik ölçütü A'yı öne alır.",
    "week-04-roster-workshop": "Şekil 4.41. Tarayıcı benzersiz kayıtları, iki farkı ve katılabilecek kişileri kayıt sırasıyla gösterir.",
    "week-04-preview-workshop": "Şekil 4.43. Önizleme başarısız olunca laboratuvarda iki hata adı görünür ve meşgul durumu temizlenir.",
    "week-04-deadline-workshop": "Şekil 4.45. Hatalı karşılaştırma iki komşu durumda geçer ve bitiş anında kalır.",
    "week-04-handler-workshop": "Şekil 4.47. Dizi ters çevrilince saklanan konum başka bir kaydı, kimlik ise yine Robotik Gecesi'ni bulur.",
    "week-04-cache-workshop": "Şekil 4.49. Yerinde güncellemeden sonra önbellekte 3 değeri durur. Güncel kayıtta 2 boş yer vardır.",
    "week-04-grouping-workshop": "Şekil 4.51. Salon nesnesi kopyalanınca başvuruya göre üçüncü bir grup oluşur. Kod grupları ve kayıt toplamları aynı kalır.",
    "week-04-lookup-workshop": "Şekil 4.53. ART-201 salon listesinde bulunmasa da Tasarım Atölyesi çizelgede görünür.",
    "week-04-transition-workshop": "Şekil 4.55. Yerel saat iki kez 01.30'u gösterir. UTC farkları ayrıdır ve zaman damgaları arasında 60 dakika vardır.",
    "week-04-edit-workshop": "Şekil 4.57. Geçerli düzenleme boş yer sayısını üçten sıfıra indirir ve notu null olarak saklar.",
    "week-04-length-workshop": "Şekil 4.59. Üç grafemlik önizleme üç simgeyi korur. Üç kod birimlik kesim bir kod noktasını yarıda bırakır.",
    "week-04-replacement-workshop": "Şekil 4.61. Şablon, işaretin yerine eşleşen etiketi yazar. Geri çağırım girilen karakterleri aynen ekler.",
    "week-04-module-order-workshop": "Şekil 4.63. Erken okuma hata verir. Sonraki çağrı ve ortak bağımlılık üç boş yer sonucunu üretir.",
    "week-04-browser-output": "Şekil 4.17. Sınanmış JavaScript modeli üç etkinlik kaydını tarayıcıdaki boş yer özetlerine dönüştürür.",
    "week-04-language-evidence": "Şekil 4.11. Sınanmış sayfa döngü izlerini, işlev dönüşlerini ve dizi işlemlerinin sonuçlarını gösterir.",
    "form-receipt": "Şekil 2.9. GET formu ile sunucu alındısı, iki konu değeri dâhil hangi alanların gönderildiğini gösterir.",
    "form-correction": "Şekil 2.10. POST yanıtında hata özeti alana bağlanır ve gönderilen seçimler korunur.",
    "layout-context-wide": "Şekil 3.14. Görüntü alanı 1140 CSS pikseli genişliğinde. Yan kartın içi tek, ana kartın içi iki sütunlu. Onarılan örnekte kayıt kodu alt satıra geçer.",
    "layout-context-narrow": "Şekil 3.15. Görüntü alanı 320 CSS pikseli genişliğinde. Çerçeveler ve kartların içindeki öğeler alt alta yerleşir.",
    "seat-check-workshop": "Şekil 4.18. Sekiz yer isteğinin yalnızca sayıya dönüştürülmesi, yazımı, kesinliği, aralığı ve boş yer durumunu denetleyen kararla karşılaştırılıyor.",
    "http-journey": "Şekil 1.19. HTTP laboratuvarı, tarayıcıdaki adresi veri isteğinin hedefiyle karşılaştırır ve 200, 304, 404 yanıtlarını gösterir.",
    "orientation-check": "Şekil 0.10. Tarayıcı kontrol noktasını, kaynak dosyayı, yerel sunucu komutunu ve sayfanın adresini gösterir.",
    "clinic-ready": "Şekil C.1. Campus Hub en az iki boş yeri olan iki etkinliği de gösterir.",
    "clinic-narrow": "Şekil C.2. Dar görüntü alanında kartlar okuma sırasını koruyarak alt alta yerleşir.",
    "clinic-error": "Şekil C.3. Eksik dosya örneğinde kullanıcı veriyi yeniden yükleyebilir.",
    "week-07-production-output": "Şekil 7.14. Üretim dizininden sunulan Campus Hub. Üç kart, derlenen uygulamanın JSON verisini aldığını, doğruladığını ve ekrana çizdiğini gösterir.",
    "native-module-preview": "Şekil 7.16. İkinci içe aktarma beş boş koltuk gösterir ve yeni kayıt eklemez. Sekmenin listesinde preview.js için bir değerlendirme vardır.",
    "native-module-missing": "Şekil 7.17. Eksik bağımlılık modülün yüklenmesini durdurur. İçe aktaran modül değerlendirme kaydı bırakmaz.",
    "native-module-media": "Şekil 7.18. Tarayıcı düz metin yanıtını değerlendirmeden önce reddeder. Değerlendirme listesine yeni kayıt eklenmez.",
    "native-module-linking": "Şekil 7.19. Tarayıcı remainingSeats dışa aktarma adının eksik olduğunu bildirir. Bağlama, giriş modülü değerlendirme kaydı bırakmadan durur.",
    "native-module-evaluation": "Şekil 7.20. runtime-error modülü bir kayıt ekler, ardından aralık hatası verir. İçe aktarma, değerlendirme başladıktan sonra reddedilir.",
    "checked-js-source": "Şekil 7.22. Denetlenen uygulama JavaScript kaynağını tarayıcıda çalıştırır. Koda yazılmış nesne beş boş koltuk verir.",
    "checked-js-json": "Şekil 7.23. Tarayıcı sayı içeren JSON'u okur. Alan denetimi ve koltuk sayısı kuralı geçilir, beş boş koltuk bulunur.",
    "checked-js-field": "Şekil 7.24. JSON çözümlenir, ancak registered alanı metindir. Çalışma zamanı okuyucusu alanı hesaplamadan önce reddeder.",
    "checked-js-range": "Şekil 7.25. İki alan da sayıdır. Kayıt sayısı kapasiteyi aştığı için model kaydı reddeder.",
    "deployment-module-missing": "Şekil 7.27. 8088'de belge yüklenir. Giriş modülü bulunamadığı için iki veri düğmesi de kapalı kalır.",
    "deployment-data-missing": "Şekil 7.28. 8089'da modül çalışır. Köke göre oluşturulan veri isteği 404 döndürür.",
    "deployment-data-ready": "Şekil 7.29. Taban yolunu kullanan işleyici JSON'u /campus/ altından ister. Sunucu 200 döndürür ve etkinlik adı görünür.",
    "server-list": "Şekil 8.2. Tarayıcı 200 yanıtını alır ve listedeki başlangıç etkinliğini gösterir.",
    "server-create": "Şekil 8.3. Sunucu 201 yanıtıyla yeni etkinliğin adresini Location başlığında döndürür.",
    "server-invalid": "Şekil 8.4. Gönderilen JSON okunur. Boş başlık, alan hatası içeren 422 yanıtına yol açar.",
    "week-05-browser-output": "Şekil 5.8. Tamamlanmış Campus Hub etkinlik gezgini etiketli filtreleri, nazik sonuç durumunu, çizilmiş etkinlik kartlarını, uygunluk bilgisini ve kaydetme denetimlerini gösterir.",
    "submit-trace-blocked": "Şekil 5.12. Boş alanın invalid olayını form yakalar. submit olayı oluşmaz.",
    "submit-trace-handled": "Şekil 5.13. Form, denetim düğmesiyle başlatılan submit olayını alır. İşleyici gezinmeyi iptal eder ve iki girdiyi gösterir.",
    "focus-restored": "Şekil 5.15. Odak çizgisi Robotik Gecesi'nin yeni düğmesini gösterir. İki gözlemde de aynı etkinlik kimliği görülür.",
    "focus-filtered": "Şekil 5.16. Kaydedilen kart listeden çıkar. Odak çizgisi ve gözlem alanı, sıradaki denetimin filtre olduğunu gösterir.",
    "form-reset-early": "Şekil 5.18. Alanlar varsayılanlarına döner. Filtreler reset dinleyicisinde okunduğu için sonuçta hâlâ Web Workshop görünür.",
    "form-reset-synced": "Şekil 5.19. Liste, çağrı tamamlandıktan sonra okunan değerlerle oluşturulur. Campus Robotics iki filtreyi de karşılar.",
    "week-06-browser-output": "Şekil 6.12. Tamamlanmış eşzamansız Campus Hub; açık bir hazır durumu, ağdan alınan etkinlik kartlarını, uygunluk bilgisini, kalıcı kaydetme durumunu ve yeniden yükleme denetimini gösterir.",
    "storage-tabs-overwritten": "Şekil 6.15. B sekmesi eski kopyadan yazınca A sekmesi [\"robotics\"] değerinin [\"web\"] ile değiştiğini bildiren olayı alır.",
    "storage-tabs-fresh": "Şekil 6.16. B sekmesi A'nın yazmasından sonra okuduğunda iki kimliği de kaydeder. A, iki kimliğin de yer aldığı listeyi alır.",
    "retry-workshop-recovered": "Şekil 6.18. İlk GET, 503 ve Retry-After: 3 döndürür. İstemci 3000 milisaniye bekler ve ikinci yanıttaki etkinliği doğrular.",
    "retry-workshop-canceled": "Şekil 6.19. İptal, planlanan beklemeyi durdurur. İkinci istek gönderilmeden işlem izi ilk GET'ten sonra sona erer.",
    "ownership-overwritten": "Şekil 6.21. Sahiplik denetlenmediğinde A daha geç biter ve Web Studio'nun yerine Robotics Night'ı gösterir.",
    "ownership-premature": "Şekil 6.22. A'nın sonucu gösterilmez, ancak B hâlâ beklerken A'nın temizliği aria-busy değerini kapatır.",
    "ownership-protected": "Şekil 6.23. Tam korumada B'nin gövdesi beklerken meşgul durumu korunur. A'nın hatası ve temizliği görünümü değiştirmez.",
    "ndjson-pending": "Şekil 6.25. Web Studio görünürken ikinci kaydın çözümlenmiş başlangıcı satır sonunu bekler.",
    "ndjson-complete": "Şekil 6.26. Üç kayıt da doğrulanmıştır. Akış tamamlanmış ve çözümlenmiş metin tamponu boşalmıştır.",
    "ndjson-unterminated": "Şekil 6.27. Son nesnenin satır sonu yoksa o nesne gösterilmez ve liste kısmi olarak işaretlenir.",
    "concurrency-queued": "Şekil 6.29. İki etkin yeri A ile B kullanır. İki gövde de beklerken C ile D kuyrukta kalır.",
    "concurrency-replaced": "Şekil 6.30. B hata verince boşalan yerde C başlar. A etkin kalırken D kuyrukta bekler.",
    "concurrency-settled": "Şekil 6.31. İşler B, C, A, D sırasıyla sonuçlanır. Tablo A, B, C, D girdi sırasını korur ve en yüksek etkin iş sayısı ikide kalır.",
    "pagination-stopped": "Şekil 6.33. Üç etkinliklik önizleme iki sayfa isteği yapar. İşlem izi, erken bitişten sonra yineleyicinin kapandığını gösterir.",
    "cache-fresh": "Şekil 6.37. İkinci okuma saklanan A salonunu kullanır. Fetch 200 alırken etkinlik için GET sayısı birde kalır.",
    "timing-blocked": "Şekil 6.41. Etkinlik yaklaşık 630 ms'de hazır olur. 100 ms gecikmeyle kurulan zamanlayıcı, ana iş parçacığındaki görev bitince çalışır.",
    "panel-event-first": "Şekil 6.44. Etkinlik geldi. Duyuru beklenirken ziyaretçi Web Studio adını görür.",
    "clinic-redirect": "Şekil 6.48. Etkinlik yolu başka bir adrese yönlendirir. Son yanıt 200 durumuyla HTML döndürür ve okuyucu JSON çözümlemeyi atlar.",
    "clinic-fallback": "Şekil 6.49. İlk yol doğrudan 200 durumuyla HTML döndürür. Medya türü denetimi okuyucuyu çözümlemeden önce durdurur.",
    "clinic-shape": "Şekil 6.50. JSON çözümleme tamamlanır. Gerekli bir alan eksik olduğu için etkinlik okuyucusu yanıtı reddeder.",
    "clinic-empty": "Şekil 6.51. Sıfır kayıt içeren geçerli bir etkinlik dizisi denetimleri geçer ve boş durum görünür.",
    "panel-notice-failed": "Şekil 6.45. Etkinlik geldikten sonra duyuru reddedilir. Duyuru hatasına rağmen etkinlik görünür kalır.",
    "panel-notice-first": "Şekil 6.46. Duyuru önce geldi. Girdi başarıyla sonuçlanır, ziyaretçi görünümünde duyuru gizli kalır.",
    "timing-comparison": "Şekil 6.42. Ağ ve dilimli iş denemelerinde zamanlayıcı sonuçtan önce çalışır. Tek uzun görev, zamanlayıcıyı işin bitimine kadar geciktirir.",
    "cache-validated": "Şekil 6.38. Sunucu koşullu GET ve 304 durumunu kaydeder. Fetch, A salonunu içeren saklanmış 200 yanıtını döndürür.",
    "cache-updated": "Şekil 6.39. Üçüncü GET eski etiketi taşır. Sunucu B salonu ve yeni etiketle 200 yanıtı verir.",
    "pagination-complete": "Şekil 6.34. Bütün etkinlikler üç istekle okunur. Üçüncü sayfa Data Clinic etkinliğini ve null devam belirtecini getirir.",
    "pagination-repeated": "Şekil 6.35. İkinci sayfa isteğin belirtecini tekrarlar. Yineleyici kısmi listeyi bildirir ve iki istekten sonra durur.",
    "week-07-browser-output": "Şekil 7.10. Test edilmiş TypeScript Campus Hub; doğrulanmış etkinlikleri, tür güvenli kategori süzmesini, kalan yer hesaplarını ve açık bir hazır durumunu gösterir.",
    "week-07-concepts-output": "Şekil 7.11. Test edilmiş kavram kanıtı sayfası; canlı bağları, literal yapılandırmayı, generic ilişkileri, eksiksiz durum işlemeyi ve kabul edilen ya da reddedilen çalışma zamanı verilerini görünür kılar.",
    "chapter-07-module-workshop": "Şekil 7.12. Modüler bir web projesi; tarayıcı yüklemesi, statik denetim, çalışma zamanı doğrulaması, otomatik testler, paket incelemesi ve üretim derlemesinden oluşan iş birliği içindeki istasyonlardan geçer.",
    "chapter-07-two-safety-gates": "Şekil 7.13. Statik TypeScript denetimi ile çalışma zamanı veri doğrulaması, farklı hata sınıflarını yakalayan ardışık iki güvenlik kapısıdır.",
}
TURKISH_MEDIA_FILES = {
    "form-receipt": ROOT / "assets" / "images" / "week-02-form-receipt-tr.png",
    "form-correction": ROOT / "assets" / "images" / "week-02-form-correction-tr.png",
    "layout-context-wide": ROOT / "assets" / "images" / "week-03-layout-wide-tr.png",
    "layout-context-narrow": ROOT / "assets" / "images" / "week-03-layout-narrow-tr.png",
    "seat-check-workshop": ROOT / "assets" / "images" / "week-04-seat-check-tr.png",
    "week-04-state-workshop": ROOT / "assets" / "images" / "week-04-state-tr.png",
    "week-04-schedule-workshop": ROOT / "assets" / "images" / "week-04-schedule-tr.png",
    "week-04-import-workshop": ROOT / "assets" / "images" / "week-04-import-tr.png",
    "week-04-room-workshop": ROOT / "assets" / "images" / "week-04-rooms-tr.png",
    "week-04-module-workshop": ROOT / "assets" / "images" / "week-04-modules-tr.png",
    "week-04-tree-workshop": ROOT / "assets" / "images" / "week-04-tree-tr.png",
    "week-04-price-workshop": ROOT / "assets" / "images" / "week-04-price-tr.png",
    "week-04-ledger-workshop": ROOT / "assets" / "images" / "week-04-ledger-tr.png",
    "week-04-ranking-workshop": ROOT / "assets" / "images" / "week-04-ranking-tr.png",
    "week-04-roster-workshop": ROOT / "assets" / "images" / "week-04-roster-tr.png",
    "week-04-preview-workshop": ROOT / "assets" / "images" / "week-04-preview-error-tr.png",
    "week-04-deadline-workshop": ROOT / "assets" / "images" / "week-04-deadline-tr.png",
    "week-04-handler-workshop": ROOT / "assets" / "images" / "week-04-handler-tr.png",
    "week-04-cache-workshop": ROOT / "assets" / "images" / "week-04-cache-tr.png",
    "week-04-grouping-workshop": ROOT / "assets" / "images" / "week-04-grouping-tr.png",
    "week-04-lookup-workshop": ROOT / "assets" / "images" / "week-04-lookup-tr.png",
    "week-04-transition-workshop": ROOT / "assets" / "images" / "week-04-transition-tr.png",
    "week-04-edit-workshop": ROOT / "assets" / "images" / "week-04-edit-tr.png",
    "week-04-length-workshop": ROOT / "assets" / "images" / "week-04-length-tr.png",
    "week-04-replacement-workshop": ROOT / "assets" / "images" / "week-04-replacement-tr.png",
    "week-04-module-order-workshop": ROOT / "assets" / "images" / "week-04-module-order-tr.png",
    "submit-trace-blocked": ROOT / "assets" / "images" / "week-05-submit-blocked-tr.png",
    "submit-trace-handled": ROOT / "assets" / "images" / "week-05-submit-handled-tr.png",
    "focus-restored": ROOT / "assets" / "images" / "week-05-focus-restored-tr.png",
    "focus-filtered": ROOT / "assets" / "images" / "week-05-focus-filtered-tr.png",
    "form-reset-early": ROOT / "assets" / "images" / "week-05-reset-early-tr.png",
    "form-reset-synced": ROOT / "assets" / "images" / "week-05-reset-synced-tr.png",
    "storage-tabs-overwritten": ROOT / "assets" / "images" / "week-06-storage-overwritten-tr.png",
    "storage-tabs-fresh": ROOT / "assets" / "images" / "week-06-storage-fresh-tr.png",
    "retry-workshop-recovered": ROOT / "assets" / "images" / "week-06-retry-recovered-tr.png",
    "retry-workshop-canceled": ROOT / "assets" / "images" / "week-06-retry-canceled-tr.png",
    "ownership-overwritten": ROOT / "assets" / "images" / "week-06-ownership-overwritten-tr.png",
    "ownership-premature": ROOT / "assets" / "images" / "week-06-ownership-premature-tr.png",
    "ownership-protected": ROOT / "assets" / "images" / "week-06-ownership-protected-tr.png",
    "ndjson-pending": ROOT / "assets" / "images" / "week-06-stream-pending-tr.png",
    "ndjson-complete": ROOT / "assets" / "images" / "week-06-stream-complete-tr.png",
    "ndjson-unterminated": ROOT / "assets" / "images" / "week-06-stream-unterminated-tr.png",
    "concurrency-queued": ROOT / "assets" / "images" / "week-06-concurrency-queued-tr.png",
    "concurrency-replaced": ROOT / "assets" / "images" / "week-06-concurrency-replaced-tr.png",
    "concurrency-settled": ROOT / "assets" / "images" / "week-06-concurrency-settled-tr.png",
    "pagination-stopped": ROOT / "assets" / "images" / "week-06-pagination-stopped-tr.png",
    "cache-fresh": ROOT / "assets" / "images" / "week-06-cache-fresh-tr.png",
    "timing-blocked": ROOT / "assets" / "images" / "week-06-timing-blocked-tr.png",
    "panel-event-first": ROOT / "assets" / "images" / "week-06-panel-event-first-tr.png",
    "clinic-redirect": ROOT / "assets" / "images" / "week-06-clinic-redirect-tr.png",
    "clinic-fallback": ROOT / "assets" / "images" / "week-06-clinic-fallback-tr.png",
    "clinic-shape": ROOT / "assets" / "images" / "week-06-clinic-shape-tr.png",
    "clinic-empty": ROOT / "assets" / "images" / "week-06-clinic-empty-tr.png",
    "native-module-preview": ROOT / "assets" / "images" / "week-07-native-preview-tr.png",
    "native-module-missing": ROOT / "assets" / "images" / "week-07-native-missing-tr.png",
    "native-module-media": ROOT / "assets" / "images" / "week-07-native-media-tr.png",
    "native-module-linking": ROOT / "assets" / "images" / "week-07-native-linking-tr.png",
    "native-module-evaluation": ROOT / "assets" / "images" / "week-07-native-evaluation-tr.png",
    "checked-js-source": ROOT / "assets" / "images" / "week-07-checked-source-tr.png",
    "checked-js-json": ROOT / "assets" / "images" / "week-07-checked-json-tr.png",
    "checked-js-field": ROOT / "assets" / "images" / "week-07-checked-field-tr.png",
    "checked-js-range": ROOT / "assets" / "images" / "week-07-checked-range-tr.png",
    "deployment-module-missing": ROOT / "assets" / "images" / "week-07-deploy-module-missing-tr.png",
    "deployment-data-missing": ROOT / "assets" / "images" / "week-07-deploy-data-missing-tr.png",
    "deployment-data-ready": ROOT / "assets" / "images" / "week-07-deploy-data-ready-tr.png",
    "server-list": ROOT / "assets" / "images" / "week-08-list-tr.png",
    "server-create": ROOT / "assets" / "images" / "week-08-create-tr.png",
    "server-invalid": ROOT / "assets" / "images" / "week-08-invalid-tr.png",
    "panel-notice-failed": ROOT / "assets" / "images" / "week-06-panel-notice-failed-tr.png",
    "panel-notice-first": ROOT / "assets" / "images" / "week-06-panel-notice-first-tr.png",
    "timing-comparison": ROOT / "assets" / "images" / "week-06-timing-comparison-tr.png",
    "cache-validated": ROOT / "assets" / "images" / "week-06-cache-validated-tr.png",
    "cache-updated": ROOT / "assets" / "images" / "week-06-cache-updated-tr.png",
    "pagination-complete": ROOT / "assets" / "images" / "week-06-pagination-complete-tr.png",
    "pagination-repeated": ROOT / "assets" / "images" / "week-06-pagination-repeated-tr.png",
    "http-journey": ROOT / "assets" / "images" / "week-01-http-journey-tr.png",
    "orientation-check": ROOT / "assets" / "images" / "orientation-check-tr.png",
    "clinic-ready": ROOT / "assets" / "images" / "clinic-ready-tr.png",
    "clinic-narrow": ROOT / "assets" / "images" / "clinic-narrow-tr.png",
    "clinic-error": ROOT / "assets" / "images" / "clinic-error-tr.png",
    "week-07-concepts-output": ROOT / "assets" / "images" / "week-07-concepts-output-tr.png",
}
AUTHOR = "Dr. Mahyar Teymournezhad"

PAGE_WIDTH, PAGE_HEIGHT = A4
LEFT_MARGIN = 22 * mm
RIGHT_MARGIN = 19 * mm
TOP_MARGIN = 22 * mm
BOTTOM_MARGIN = 19 * mm
CONTENT_WIDTH = PAGE_WIDTH - LEFT_MARGIN - RIGHT_MARGIN

INK = HexColor("#172033")
MUTED = HexColor("#5D6678")
NAVY = HexColor("#12355B")
BLUE = HexColor("#146C94")
TEAL = HexColor("#168C8C")
PALE_BLUE = HexColor("#EAF4F8")
PALE_TEAL = HexColor("#E7F5F2")
PALE_GOLD = HexColor("#FFF4D6")
RULE = HexColor("#CAD4DF")
CODE_BG = HexColor("#F3F5F7")
WHITE = colors.white


def find_font_directory() -> Path:
    candidates: list[Path] = []
    if os.getenv("COURSE_BOOK_FONT_DIR"):
        candidates.append(Path(os.environ["COURSE_BOOK_FONT_DIR"]))
    candidates.extend(
        [
            ROOT / "assets" / "fonts",
            Path(r"C:\texlive\2026\texmf-dist\fonts\truetype\public\dejavu"),
            Path(r"C:\Windows\Fonts"),
            Path("/usr/share/fonts/truetype/dejavu"),
            Path("/Library/Fonts"),
        ]
    )
    required = ["DejaVuSans.ttf", "DejaVuSerif.ttf", "DejaVuSansMono.ttf"]
    for candidate in candidates:
        if all((candidate / name).exists() for name in required):
            return candidate
    raise FileNotFoundError(
        "DejaVu fonts were not found. Install them or set COURSE_BOOK_FONT_DIR."
    )


def register_fonts() -> None:
    font_dir = find_font_directory()
    font_files = {
        "BookSans": "DejaVuSans.ttf",
        "BookSans-Bold": "DejaVuSans-Bold.ttf",
        "BookSans-Italic": "DejaVuSans-Oblique.ttf",
        "BookSerif": "DejaVuSerif.ttf",
        "BookSerif-Bold": "DejaVuSerif-Bold.ttf",
        "BookSerif-Italic": "DejaVuSerif-Italic.ttf",
        "BookMono": "DejaVuSansMono.ttf",
        "BookMono-Bold": "DejaVuSansMono-Bold.ttf",
    }
    for name, filename in font_files.items():
        pdfmetrics.registerFont(TTFont(name, str(font_dir / filename)))
    pdfmetrics.registerFontFamily(
        "BookSans",
        normal="BookSans",
        bold="BookSans-Bold",
        italic="BookSans-Italic",
        boldItalic="BookSans-Bold",
    )
    pdfmetrics.registerFontFamily(
        "BookSerif",
        normal="BookSerif",
        bold="BookSerif-Bold",
        italic="BookSerif-Italic",
        boldItalic="BookSerif-Bold",
    )


def normalize_text(value: str) -> str:
    replacements = {
        "\u2010": "-",
        "\u2011": "-",
        "\u2012": "-",
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\u2192": "->",
        "\u2190": "<-",
        "\u00a0": " ",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value


def make_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    styles = {
        "body": ParagraphStyle(
            "BookBody",
            parent=base["BodyText"],
            fontName="BookSerif",
            fontSize=9.4,
            leading=14,
            textColor=INK,
            spaceAfter=7,
            splitLongWords=False,
            allowWidows=0,
            allowOrphans=0,
        ),
        "small": ParagraphStyle(
            "BookSmall",
            fontName="BookSans",
            fontSize=7.6,
            leading=10.5,
            textColor=MUTED,
        ),
        "table-header": ParagraphStyle(
            "BookTableHeader",
            fontName="BookSans-Bold",
            fontSize=7.4,
            leading=9.6,
            textColor=WHITE,
        ),
        "caption": ParagraphStyle(
            "BookCaption",
            fontName="BookSans-Italic",
            fontSize=7.1,
            leading=10,
            textColor=MUTED,
            leftIndent=4 * mm,
            rightIndent=4 * mm,
            spaceAfter=5,
        ),
        "table-caption": ParagraphStyle(
            "BookTableCaption",
            fontName="BookSans-Bold",
            fontSize=8.2,
            leading=11,
            textColor=NAVY,
            spaceBefore=5,
            spaceAfter=4,
            keepWithNext=True,
        ),
        "h1": ParagraphStyle(
            "Heading1",
            fontName="BookSans-Bold",
            fontSize=20,
            leading=24,
            textColor=NAVY,
            spaceBefore=10,
            spaceAfter=10,
            keepWithNext=True,
        ),
        "h2": ParagraphStyle(
            "Heading2",
            fontName="BookSans-Bold",
            fontSize=14,
            leading=18,
            textColor=BLUE,
            spaceBefore=13,
            spaceAfter=6,
            keepWithNext=True,
        ),
        "h3": ParagraphStyle(
            "Heading3",
            fontName="BookSans-Bold",
            fontSize=11.2,
            leading=14,
            textColor=TEAL,
            spaceBefore=9,
            spaceAfter=4,
            keepWithNext=True,
        ),
        "h4": ParagraphStyle(
            "Heading4",
            fontName="BookSans-Bold",
            fontSize=9.5,
            leading=12,
            textColor=INK,
            spaceBefore=7,
            spaceAfter=3,
            keepWithNext=True,
        ),
        "quote": ParagraphStyle(
            "BookQuote",
            fontName="BookSerif-Italic",
            fontSize=9.5,
            leading=14,
            textColor=NAVY,
            leftIndent=10,
            rightIndent=8,
            borderColor=TEAL,
            borderWidth=0,
            borderPadding=(7, 9, 7, 10),
            backColor=PALE_TEAL,
            spaceBefore=5,
            spaceAfter=9,
        ),
        "code": ParagraphStyle(
            "BookCode",
            fontName="BookMono",
            fontSize=7.1,
            leading=10,
            textColor=INK,
            leftIndent=7,
            rightIndent=7,
            borderColor=RULE,
            borderWidth=0.5,
            borderPadding=7,
            backColor=CODE_BG,
            spaceBefore=4,
            spaceAfter=8,
        ),
        "list": ParagraphStyle(
            "BookList",
            parent=base["BodyText"],
            fontName="BookSerif",
            fontSize=9.2,
            leading=13.5,
            textColor=INK,
            leftIndent=3,
            spaceAfter=2,
        ),
        "toc-title": ParagraphStyle(
            "TOCTitle",
            fontName="BookSans-Bold",
            fontSize=22,
            leading=26,
            textColor=NAVY,
            spaceAfter=15,
        ),
        "front-title": ParagraphStyle(
            "FrontTitle",
            fontName="BookSans-Bold",
            fontSize=17,
            leading=21,
            textColor=NAVY,
            spaceAfter=8,
        ),
        "front-heading": ParagraphStyle(
            "FrontHeading",
            fontName="BookSans-Bold",
            fontSize=12,
            leading=15,
            textColor=BLUE,
            spaceBefore=10,
            spaceAfter=5,
            keepWithNext=True,
        ),
    }
    return styles


def inline_markup(text: str) -> str:
    text = normalize_text(text.strip())
    tokens: list[str] = []

    def hold(value: str) -> str:
        tokens.append(value)
        return f"@@TOKEN{len(tokens) - 1}@@"

    text = re.sub(
        r"`([^`]+)`",
        lambda match: hold(
            f'<font name="BookMono" color="#12355B">{html.escape(normalize_text(match.group(1)))}</font>'
        ),
        text,
    )
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        lambda match: hold(
            f'<a href="{html.escape(match.group(2), quote=True)}" color="#146C94"><u>{html.escape(match.group(1))}</u></a>'
        ),
        text,
    )
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda match: hold(html.escape(match.group(1))),
        text,
    )
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    for index in reversed(range(len(tokens))):
        token = tokens[index]
        text = text.replace(f"@@TOKEN{index}@@", token)
    return text


class WebSequenceDiagram(Flowable):
    def __init__(self, width: float):
        super().__init__()
        self.width = width
        self.height = 97 * mm

    @staticmethod
    def _arrow(canvas, x1, y1, x2, y2, color=TEAL):
        dx, dy = x2 - x1, y2 - y1
        length = math.hypot(dx, dy)
        if length == 0:
            return
        ux, uy = dx / length, dy / length
        px, py = -uy, ux
        head_length = 2.5 * mm
        head_half_width = 1.2 * mm
        base_x, base_y = x2 - ux * head_length, y2 - uy * head_length
        canvas.setStrokeColor(color)
        canvas.setLineWidth(0.9)
        canvas.setLineCap(1)
        canvas.setLineJoin(1)
        canvas.line(x1, y1, x2, y2)
        canvas.line(base_x + px * head_half_width, base_y + py * head_half_width, x2, y2)
        canvas.line(base_x - px * head_half_width, base_y - py * head_half_width, x2, y2)

    def draw(self) -> None:
        canvas = self.canv
        labels = ["User", "Browser", "DNS resolver", "Web server"]
        # Keep every participant box inside the available text width.  The final
        # centre is derived from the actual frame instead of an A4-specific guess.
        x_values = [18 * mm, 59 * mm, 108 * mm, self.width - 18 * mm]
        top = self.height - 13 * mm

        canvas.setFont("BookSans-Bold", 7.8)
        for x, label in zip(x_values, labels):
            canvas.setFillColor(PALE_BLUE)
            canvas.setStrokeColor(BLUE)
            canvas.roundRect(x - 15 * mm, top - 4 * mm, 30 * mm, 9 * mm, 2 * mm, fill=1)
            canvas.setFillColor(INK)
            canvas.drawCentredString(x, top - 0.5 * mm, label)
            canvas.setStrokeColor(RULE)
            canvas.setDash(2, 2)
            canvas.line(x, top - 5 * mm, x, 7 * mm)
            canvas.setDash()

        events = [
            (0, 1, "Navigate to HTTPS URL"),
            (1, 2, "Resolve host name"),
            (2, 1, "Return address information"),
            (1, 3, "Connect and establish TLS"),
            (1, 3, "Send HTTP request"),
            (3, 1, "Return HTTP response"),
            (1, 1, "Parse HTML; discover resources"),
            (1, 3, "Request additional resources"),
            (3, 1, "Return additional responses"),
            (1, 1, "Layout and paint"),
        ]
        y = top - 11 * mm
        canvas.setFont("BookSans", 6.7)
        for source, target, label in events:
            start = x_values[source]
            end = x_values[target]
            canvas.setStrokeColor(TEAL if source != target else BLUE)
            if source == target:
                canvas.line(start, y, start + 12 * mm, y)
                canvas.line(start + 12 * mm, y, start + 12 * mm, y - 4 * mm)
                self._arrow(canvas, start + 12 * mm, y - 4 * mm, start, y - 4 * mm, color=BLUE)
                text_x = start + 15 * mm
                text_y = y - 2.8 * mm
            else:
                self._arrow(canvas, start, y, end, y, color=TEAL)
                text_x = (start + end) / 2
                text_y = y + 1.5 * mm
            canvas.setFillColor(INK)
            canvas.drawCentredString(text_x, text_y, label)
            y -= 7 * mm
        canvas.setFillColor(MUTED)
        canvas.setFont("BookSans-Italic", 6.8)
        canvas.drawString(
            4 * mm,
            2.5 * mm,
            "Figure 1.7. A page navigation coordinates naming, connection security, HTTP exchanges, parsing, and rendering.",
        )


class ConceptFigure(Flowable):
    """A deterministic vector illustration for one foundational concept."""

    captions = {
        "terminal-directory-rescue": "Figure 0.3. npm searches for package.json in the terminal's current project directory.",
        "javascript-runtime-map": "Figure 0.4. JavaScript runs in browsers and Node.js, while each environment supplies different host APIs.",
        "two-terminal-model": "Figure 0.6. The server and command terminals are ordinary terminals with different current jobs.",
        "server-browser-evidence": "Figure 0.7. Terminal output and a browser page together prove that localhost is responding.",
        "network-panel": "Figure 0.8. Network records requests; select the document row to inspect HTTP evidence.",
        "enoent-diagnosis": "Figure 0.9. A hypothetical ENOENT path can reveal where npm looked for package.json.",
        "web-layers": "Figure 1.1. The Web is one application built on Internet infrastructure.",
        "url-anatomy": "Figure 1.6. A URL is a structured identifier whose components have distinct roles.",
        "protocol-stack": "Figure 1.9. Two common HTTPS stacks. Read each column from the web content down to the network link.",
        "dns-resolution": "Figure 1.11. A recursive resolver follows the DNS hierarchy and caches the answer.",
        "http-exchange": "Figure 1.12. HTTP separates client request intent from server response outcome.",
        "browser-pipeline": "Figure 1.13. Browsers transform bytes and resources into pixels and interaction.",
        "debugging-loop": "Figure 1.15. Evidence-driven debugging is a repeatable scientific loop.",
        "html-tree": "Figure 1.16. Nested HTML elements become a document tree.",
        "git-workflow": "Figure 1.18. Git moves selected changes from the working tree into durable history.",
        "html-edit-preview-workflow": "Figure 2.1. Editing, saving, serving, requesting, and rendering are distinct steps in the Campus Hub feedback loop.",
        "html-anatomy": "Figure 2.4. An HTML element combines tags, attributes, content, and a parsed DOM representation.",
        "semantic-landmarks": "Figure 2.2. Semantic landmarks divide a page into named, navigable regions.",
        "form-data-flow": "Figure 2.5. Labels identify controls; names carry values across the request boundary.",
        "accessibility-tree": "Figure 2.7. HTML and browser state contribute to a platform accessibility representation.",
        "css-rule-anatomy": "Figure 3.1. A CSS rule connects a selector to a declaration block containing property-and-value proposals.",
        "selector-matching": "Figure 3.2. Selectors express different relationships and produce different sets of matched elements.",
        "css-cascade": "Figure 3.3. The cascade resolves relevant declarations through an ordered decision process.",
        "box-model": "Figure 3.4. Padding, border, and margin surround an element's content box.",
        "logical-axes": "Figure 3.5. Logical inline and block axes follow writing mode and direction instead of assuming physical sides.",
        "rem-em-scale": "Figure 3.6. Every rem length uses one root reference, while em can follow a component's local font-size chain.",
        "layout-systems": "Figure 3.7. Flexbox coordinates one primary axis; Grid coordinates rows and columns.",
        "responsive-reflow": "Figure 3.8. Responsive constraints reflow the same content without changing its meaning.",
        "container-query": "Figure 3.12. One component can adapt to the inline size of its own container at a single viewport width.",
        "css-devtools-evidence": "Figure 3.13. CSS debugging traces evidence from resource loading through matching, cascade, computed values, and layout.",
        "javascript-first-run-workflow": "Figure 4.1. A first program moves through an observable edit-save-run-check-record cycle.",
        "javascript-source-command-output": "Figure 4.2. The saved source file, shell command, runtime process, and terminal output are related but distinct.",
        "browser-javascript-load-path": "Figure 4.3. The browser requests HTML, discovers and requests JavaScript, executes it, and exposes Console evidence.",
        "javascript-four-file-map": "Figure 4.4. Three JavaScript paths connect source files to their host runtimes and outputs.",
        "javascript-host-boundary": "Figure 4.5. The ECMAScript language runs inside a host; browsers and Node.js add different environment APIs.",
        "javascript-evaluation": "Figure 4.6. Evaluation produces a value, and a declaration connects that value to a binding name.",
        "javascript-control-flow": "Figure 4.7. Branches and loops choose the next step through conditions and progress.",
        "function-call-boundary": "Figure 4.8. A function receives arguments, works locally, then returns a value or raises an error.",
        "javascript-array-indexes": "Figure 4.9. Array indexes begin at zero, so a three-element array has length 3 and a final valid index of 2.",
        "javascript-array-pipeline": "Figure 4.10. Filtering and mapping derive a result without changing the source array.",
        "value-reference-identity": "Figure 4.12. Primitive assignment copies a value, while object assignment can give two bindings the same object identity.",
        "javascript-debugging": "Figure 4.13. JavaScript debugging follows evidence from the observed failure to the violated contract and verified repair.",
        "javascript-call-stack-closure": "Figure 4.14. Calls form a stack; a closure retains its defining lexical binding.",
        "javascript-prototype-chain": "Figure 4.15. Property lookup follows prototype links until a match or null.",
        "javascript-module-graph": "Figure 4.16. Browser and test entries import the same domain module.",
        "javascript-loop-trace": "Figure 4.19. Three iterations accumulate 7 seats. At i = 3 the test fails and the loop exits before reading the array.",
        "javascript-index-workflow": "Figure 4.20. Build an index once from event IDs, then reuse it for lookups. A stored zero and an absent key produce different results.",
        "javascript-state-identity": "Figure 4.22. After the shallow copy writes Lab C, both shared references see it. The path copy retains Lab B and the snapshot retains Lab A.",
        "javascript-schedule-flow": "Figure 4.24. The search uses prepared keys and shows the original title. Both clocks format the stored instant.",
        "javascript-import-flow": "Figure 4.26. An import replaces the current list after parsing and validation succeed. A failure leaves the current list available.",
        "javascript-room-pattern": "Figure 4.28. Named groups capture the building, floor, and room. Campus rules check the captured fields.",
        "javascript-live-import": "Figure 4.30. Two modules read the updated seat count. The entry also keeps the number it read at startup.",
        "javascript-programme-tree": "Figure 4.32. Each group returns the sum of its children's seats. The Campus Hub root returns five.",
        "javascript-price-flow": "Figure 4.34. Decimal text becomes an exact total in kuruş before it is formatted for display.",
        "javascript-ledger-flow": "Figure 4.36. A public method checks the request before changing private state. A getter reads the result.",
        "javascript-ranking-tie": "Figure 4.38. Both events have two seats. The second comparison changes the order of the tied pair.",
        "javascript-roster-overlap": "Figure 4.40. The overlap contains eligible participants. The two outer regions answer different follow-up questions.",
        "javascript-preview-cause": "Figure 4.42. The preview error keeps the constructor failure as its cause. Cleanup runs before the result reaches the page.",
        "javascript-deadline-boundary": "Figure 4.44. The deadline is the first instant at which registration is closed.",
        "javascript-loop-closure": "Figure 4.46. After the loop, var callbacks read one shared binding and let callbacks read their own iteration bindings.",
        "javascript-seat-cache": "Figure 4.48. Editing an object preserves its cache key. Replacing it gives the reader a new key.",
        "javascript-room-grouping": "Figure 4.50. The same schedule forms different groups when the selector returns a name, an object, or a code.",
        "javascript-room-lookup": "Figure 4.52. Repeated scans make six code comparisons. An index built from two rooms answers four lookups.",
        "javascript-clock-transition": "Figure 4.54. New York skips an hour in spring and repeats the 01:00 hour in autumn.",
        "javascript-event-edit": "Figure 4.56. An omitted note keeps the current value. Sending null clears it. A string sets its new value.",
        "javascript-title-length": "Figure 4.58. Four grapheme clusters contain seven code points, ten UTF-16 code units, and nineteen UTF-8 bytes.",
        "javascript-text-replacement": "Figure 4.60. A replacement template expands a match token. A callback inserts its return value directly.",
        "javascript-module-order": "Figure 4.62. The first two graphs have the same cycle. The third gives capacity an independent owner.",
        "dom-source-live-tree": "Figure 5.1. HTML source is parsed into a live DOM tree whose current state contributes to rendered pixels.",
        "dom-interface-map": "Figure 5.2. DOM interfaces specialize from Node to Element and HTMLElement, while Text remains a different kind of Node.",
        "safe-dom-content": "Figure 5.3. textContent treats input as text; innerHTML parses markup and requires trusted HTML.",
        "state-render-loop": "Figure 5.4. User input produces an event, the handler derives new state, and rendering makes the DOM represent that state.",
        "event-propagation": "Figure 5.5. One click follows a propagation path through capture, target, and bubble phases.",
        "event-delegation": "Figure 5.6. A stable list handles bubbled clicks from current and future save buttons by matching the target's nearest control.",
        "form-submit-validation": "Figure 5.7. Form data passes native constraints, optional JavaScript handling, and server validation.",
        "dom-read-decide-write": "Figure 5.9. Grouping DOM reads, decisions, and writes helps the browser combine visual work.",
        "mutation-observer-batch": "Figure 5.10. Events report occurrences; a mutation observer later receives a batch of DOM change records.",
        "shadow-dom-boundary": "Figure 5.11. A shadow host connects light DOM, an encapsulated shadow tree, slots, and a retargeted public event path.",
        "dom-focus-restoration": "Figure 5.14. Keep the event identifier while replacing the cards. It lets you locate the new button, or choose a stable focus destination if the action disappeared.",
        "form-reset-order": "Figure 5.17. The reset event runs before restoration. If the event proceeds, read the new control values after form.reset() returns.",
        "async-event-loop": "Figure 6.1. Browser facilities wait outside the JavaScript stack, then schedule tasks or microtasks that run to completion on the stack.",
        "promise-states": "Figure 6.2. A promise is pending until it settles once as fulfilled or rejected; resolution may adopt another promise's eventual state.",
        "async-await-suspension": "Figure 6.3. await suspends only the current async function while its caller and the browser remain able to continue.",
        "fetch-pipeline": "Figure 6.4. Fetch crosses several boundaries: request, HTTP response, body decoding, data validation, state, and rendering.",
        "async-failure-boundaries": "Figure 6.5. Different failure boundaries require different evidence and different user-facing responses.",
        "async-cancellation-race": "Figure 6.6. Cancellation and a latest-request guard prevent an obsolete response from replacing newer state.",
        "cors-preflight": "Figure 6.7. A cross-origin non-simple request may require a preflight before the browser permits the actual response to reach JavaScript.",
        "browser-storage-scopes": "Figure 6.8. Memory, session storage, local storage, and IndexedDB differ in lifetime, capacity, and access cost.",
        "fetch-body-lifecycle": "Figure 6.9. A response body is consumed once; clone must branch the stream before either consumer reads it.",
        "response-workshop-gate": "Figure 6.13. The workshop holds a 200 response open after headers. Release permits decoding and validation. Cancel stops the pending read.",
        "two-tab-storage-flow": "Figure 6.14. Tab B's empty snapshot predates Tab A's save. Writing a new list from that snapshot replaces the whole shared value.",
        "retry-workshop-gate": "Figure 6.17. A retry requires an eligible status, an available attempt, and time to wait. Cancellation can stop the operation before the next GET.",
        "response-ownership-order": "Figure 6.20. B takes ownership when it starts. A still finishes later, but its result cannot replace B's view when ownership is checked.",
        "ndjson-record-boundaries": "Figure 6.24. The decoder waits for the second byte of ö. The line buffer then waits for a line feed before publishing the second event.",
        "concurrency-admission": "Figure 6.28. B settles and releases its slot. C starts while A is still active, and D remains queued.",
        "pagination-demand": "Figure 6.32. The preview consumes two events from page one and one from page two. The early break closes the iterator after two requests.",
        "http-cache-workshop": "Figure 6.36. For one event address, three reads can reuse a response, validate the saved copy, or fetch its replacement.",
        "timing-workshop": "Figure 6.40. The probe can run during the response wait or between short slices. One continuous task delays the probe until the end. The timing is schematic.",
        "panel-order": "Figure 6.43. Inspect the middle column while one source is still pending. Each row is a different trial.",
        "clinic-response-paths": "Figure 6.47. A redirect chain and a direct HTML reply both end with status 200 and HTML. Read each route from left to right.",
        "accessible-async-state": "Figure 6.10. One request moves through perceivable busy, success, empty, or error states while focus remains under the user's control.",
        "storage-reliability-boundaries": "Figure 6.11. Storage scope, quota, retention, and authority are independent guarantees and must be reasoned about separately.",
        "module-graph-resolution": "Figure 7.1. The browser entry imports boundary and domain modules, while shared types document relationships without becoming runtime values.",
        "native-module-phases": "Figure 7.15. Read left to right to follow a native module graph from fetching to evaluation. Each step supplies the next.",
        "checked-js-paths": "Figure 7.21. TypeScript checks the source call. In the browser, the field reader and model check the actual data.",
        "deployment-base": "Figure 7.26. Both hosts serve the document under /campus/. Only the build with a matching base requests the entry module at its deployed address.",
        "server-request-flow": "Figure 8.1. An event is stored only after media type checking, JSON parsing, and field validation succeed.",
        "module-specifier-resolution": "Figure 7.2. Relative, root-relative, absolute, and bare specifiers need different resolution evidence.",
        "package-lock-install": "Figure 7.3. The manifest declares requirements, the lockfile records exact resolution, and npm generates the installed dependency tree.",
        "dependency-trust-gate": "Figure 7.4. A dependency should pass need, maintenance, ownership, license, advisory, and lockfile review before entering the project.",
        "toolchain-evidence-lanes": "Figure 7.5. Formatting, linting, type checking, tests, build, and browser inspection provide complementary evidence rather than one universal proof.",
        "vite-dev-build": "Figure 7.6. Vite serves transformed modules for fast development and separately emits optimized static assets for production.",
        "typescript-erasure": "Figure 7.7. TypeScript analyzes source, type-only syntax is erased, and the browser executes generated JavaScript.",
        "discriminated-union": "Figure 7.8. A discriminant narrows one legal loading state and makes an omitted state visible to exhaustive checking.",
        "unknown-validation-boundary": "Figure 7.9. External JSON remains unknown until runtime validation establishes the application contract.",
    }

    turkish_captions = {
        "javascript-first-run-workflow": "Şekil 4.1. İlk programı düzenleyin, kaydedin, çalıştırın, denetleyin ve gözleminizi kaydedin.",
        "javascript-source-command-output": "Şekil 4.2. Kaynak dosya, kabuk komutu, çalışma ortamı ve terminal çıktısı farklı görevler üstlenir.",
        "browser-javascript-load-path": "Şekil 4.3. Tarayıcı HTML'yi ister, betiği bulup yükler ve yürütmenin sonucunu gösterir.",
        "javascript-four-file-map": "Şekil 4.4. JavaScript'in üç çalışma yolu, dosyaları ilgili ortamlara ve çıktılara bağlar.",
        "javascript-host-boundary": "Şekil 4.5. ECMAScript kuralları ortaktır. Tarayıcı ve Node.js kendi programlama arayüzlerini sağlar.",
        "javascript-evaluation": "Şekil 4.6. İfade bir değer üretir. Bildirim bu değeri bir ada bağlar.",
        "javascript-control-flow": "Şekil 4.7. Dallar ve döngüler sonraki adımı koşul değerlendirerek seçer.",
        "function-call-boundary": "Şekil 4.8. Çağrı argümanları alır. İşlev yerel hesaplamayı yapar, değer döndürür veya hata atar.",
        "javascript-array-indexes": "Şekil 4.9. Üç öğeli dizinin uzunluğu 3, ilk dizini 0, son geçerli dizini 2'dir.",
        "javascript-array-pipeline": "Şekil 4.10. Filtreleme ve eşleme kaynak dizinin yapısını değiştirmeden bir sonuç türetir.",
        "value-reference-identity": "Şekil 4.12. İki bağlama aynı nesneye başvurabilir. Birinde gözlenen özellik değişikliği diğerinden de okunur.",
        "javascript-debugging": "Şekil 4.13. Gözlenen hatadan başlayıp ihlal edilen kurala ve sınanmış onarıma ilerleyin.",
        "javascript-call-stack-closure": "Şekil 4.14. Etkin çağrılar yığını oluşturur. Kapanış tanımlandığı kapsamdaki bağlamaya ulaşır.",
        "javascript-prototype-chain": "Şekil 4.15. Özellik araması ilk eşleşmeye veya null prototipe kadar sürer.",
        "javascript-module-graph": "Şekil 4.16. Tarayıcı ve sınama girişleri aynı model modülünü içe aktarır.",
        "javascript-loop-trace": "Şekil 4.19. Üç turda toplam 7 olur. i = 3 olduğunda koşul sağlanmaz ve dizi okunmadan döngü biter.",
        "javascript-index-workflow": "Şekil 4.20. Etkinlik kimliklerinden bir kez dizin kurup aramalarda kullanın. Kayıtlı sıfır ile eksik anahtar ayrı sonuç verir.",
        "javascript-state-identity": "Şekil 4.22. Sığ kopya Lab C yazınca ortak iki başvuru bu değeri görür. Yol kopyası Lab B, anlık kopya Lab A değerini korur.",
        "javascript-schedule-flow": "Şekil 4.24. Arama hazırlanan anahtarlarla yapılır ve özgün başlık gösterilir. İki saat de saklanan anı biçimlendirir.",
        "javascript-import-flow": "Şekil 4.26. Ayrıştırma ve doğrulama tamamlanınca güncel liste değiştirilir. Hata oluşursa önceki liste kullanılabilir.",
        "javascript-room-pattern": "Şekil 4.28. Adlandırılmış gruplar bina, kat ve derslik alanlarını yakalar. Kampüs kuralları bu alanları denetler.",
        "javascript-live-import": "Şekil 4.30. İki modül güncel yer sayısını okur. Giriş modülü açılışta okuduğu sayıyı da saklar.",
        "javascript-programme-tree": "Şekil 4.32. Her grup çocuklarının boş yer toplamını döndürür. Campus Hub kökü beş yer döndürür.",
        "javascript-price-flow": "Şekil 4.34. Ondalık metinden önce kuruş cinsinden kesin toplam hesaplanır, ardından gösterim için biçimlendirilir.",
        "javascript-ledger-flow": "Şekil 4.36. Açık yöntem özel durumu değiştirmeden önce isteği denetler. Okuyucu sonucu verir.",
        "javascript-ranking-tie": "Şekil 4.38. İki etkinliğin de iki boş yeri vardır. İkinci ölçüt eşit ikilinin sırasını değiştirir.",
        "javascript-roster-overlap": "Şekil 4.40. Kesişimde atölyeye katılabilecek kişiler vardır. Dış bölgeler iki ayrı takip listesi oluşturur.",
        "javascript-preview-cause": "Şekil 4.42. Önizleme hatası yapıcının hatasını neden olarak saklar. Sonuç sayfaya ulaşmadan temizleme çalışır.",
        "javascript-deadline-boundary": "Şekil 4.44. Bitiş anı, kaydın kapalı olduğu ilk andır.",
        "javascript-loop-closure": "Şekil 4.46. Döngüden sonra var geri çağırımları tek bağlamayı, let geri çağırımları kendi yineleme bağlamalarını okur.",
        "javascript-seat-cache": "Şekil 4.48. Nesne yerinde düzenlenince önbellek anahtarı korunur. Yeni nesne, okuyucuya yeni bir anahtar verir.",
        "javascript-room-grouping": "Şekil 4.50. Aynı çizelge, seçilen anahtar salon adı, nesnesi veya kodu olduğunda farklı gruplar oluşturur.",
        "javascript-room-lookup": "Şekil 4.52. Tekrarlanan taramalarda altı kod karşılaştırması yapılır. İki salonla kurulan dizin dört aramayı yanıtlar.",
        "javascript-clock-transition": "Şekil 4.54. New York saati ilkbaharda bir saati atlar, sonbaharda 01.00 dilimini tekrarlar.",
        "javascript-event-edit": "Şekil 4.56. Anahtar gönderilmezse not korunur. null notu kaldırır, metin ise yeni değeri belirler.",
        "javascript-title-length": "Şekil 4.58. Dört grafem kümesi yedi kod noktası, on UTF-16 kod birimi ve on dokuz UTF-8 baytı içerir.",
        "javascript-text-replacement": "Şekil 4.60. Şablon eşleşme işaretini yorumlar. Geri çağırım dönen değeri doğrudan ekler.",
        "javascript-module-order": "Şekil 4.62. İlk iki ağda aynı döngü vardır. Üçüncü ağ kapasiteyi bağımsız bir modüle verir.",
        "dom-source-live-tree": "Şekil 5.1. HTML kaynağı, geçerli durumu ekrandaki piksellere katkı veren canlı DOM ağacına ayrıştırılır.",
        "dom-interface-map": "Şekil 5.2. DOM arayüzleri Node'dan Element ve HTMLElement'e özelleşir; Text ise farklı bir Node türüdür.",
        "safe-dom-content": "Şekil 5.3. textContent girdiyi metin sayar; innerHTML işaretlemeyi ayrıştırır ve güvenilir HTML gerektirir.",
        "state-render-loop": "Şekil 5.4. Kullanıcı girdisi olay üretir, işleyici yeni durumu türetir ve çizim DOM'u bu duruma uyarlar.",
        "event-propagation": "Şekil 5.5. Tek tıklama yakalama, hedef ve kabarcıklanma aşamalarından oluşan yayılma yolunu izler.",
        "event-delegation": "Şekil 5.6. Kararlı liste, hedefin en yakın denetimini eşleştirerek mevcut ve gelecekteki kaydetme düğmelerinden kabarcıklanan tıklamaları işler.",
        "form-submit-validation": "Şekil 5.7. Form verisi yerel kısıtlardan, isteğe bağlı JavaScript işlemesinden ve sunucu doğrulamasından geçer.",
        "dom-read-decide-write": "Şekil 5.9. DOM okumalarını, kararları ve yazmaları gruplamak tarayıcının görsel işi birleştirmesine yardım eder.",
        "mutation-observer-batch": "Şekil 5.10. Olaylar oluşumları bildirir; değişiklik gözlemcisi DOM değişiklik kayıtlarını daha sonra toplu alır.",
        "shadow-dom-boundary": "Şekil 5.11. Shadow host; light DOM, kapsüllenmiş gölge ağacı, slotlar ve yeniden hedeflenen genel olay yolunu bağlar.",
        "dom-focus-restoration": "Şekil 5.14. Kartları yenilerken etkinlik kimliğini saklayın. Bu kimlikle yeni düğmeyi bulun. Eylem görünümden çıktıysa odağı görünür kalan uygun bir denetime verin.",
        "form-reset-order": "Şekil 5.17. reset olayı geri yüklemeden önce çalışır. Olay iptal edilmezse form.reset() çağrısı tamamlandığında yeni değerleri okuyun.",
        "async-event-loop": "Şekil 6.1. Tarayıcı olanakları JavaScript yığınının dışında bekler; ardından yığında tamamlanarak çalışan task veya microtask zamanlar.",
        "promise-states": "Şekil 6.2. Promise beklemededir ve yalnız bir kez fulfilled ya da rejected olarak sonuçlanır; çözülme başka bir promise'in sonucunu benimseyebilir.",
        "async-await-suspension": "Şekil 6.3. await yalnızca içinde bulunduğu async işlevi askıya alır; çağıran kod ve tarayıcı çalışmayı sürdürebilir.",
        "fetch-pipeline": "Şekil 6.4. Fetch; istek, HTTP yanıtı, gövde çözme, veri doğrulama, durum ve çizim sınırlarını geçer.",
        "async-failure-boundaries": "Şekil 6.5. Farklı hata sınırları farklı kanıtlar ve kullanıcıya yönelik farklı yanıtlar gerektirir.",
        "async-cancellation-race": "Şekil 6.6. İptal ve en-son-istek koruması, eski bir yanıtın daha yeni durumu değiştirmesini önler.",
        "cors-preflight": "Şekil 6.7. Basit olmayan kaynaklar arası istek, gerçek yanıtın JavaScript'e ulaşmasından önce preflight gerektirebilir.",
        "browser-storage-scopes": "Şekil 6.8. Bellek, sessionStorage, localStorage ve IndexedDB yaşam süresi, kapasite ve erişim maliyeti bakımından ayrılır.",
        "fetch-body-lifecycle": "Şekil 6.9. Response gövdesi bir kez tüketilir; clone iki tüketiciden biri okumadan önce stream'i dallandırmalıdır.",
        "response-workshop-gate": "Şekil 6.13. Atölye 200 yanıtını başlıklardan sonra açık tutar. Gövde tamamlanınca çözümleme ve doğrulama yapılır. İptal bekleyen okumayı durdurur.",
        "two-tab-storage-flow": "Şekil 6.14. B sekmesinin boş kopyası A'nın kaydından önce alınmıştır. Bu kopyadan türetilen liste, ortak değerin tamamının üzerine yazılır.",
        "retry-workshop-gate": "Şekil 6.17. Yeniden deneme için uygun durum kodu, kalan deneme hakkı ve yeterli süre gerekir. İptal işlemi bir sonraki GET'ten önce durdurabilir.",
        "response-ownership-order": "Şekil 6.20. B başlarken görünümün sahibi olur. A daha sonra tamamlansa bile sahiplik denetlendiğinde B'nin görünümünü değiştiremez.",
        "ndjson-record-boundaries": "Şekil 6.24. Çözücü ö karakterinin ikinci baytını bekler. Satır tamponu, ikinci etkinlik gösterilmeden önce satır beslemesini bekler.",
        "concurrency-admission": "Şekil 6.28. B sonuçlanınca yeri boşalır. A çalışmayı sürdürürken C başlar ve D kuyrukta kalır.",
        "pagination-demand": "Şekil 6.32. Önizleme ilk sayfadan iki, ikinci sayfadan bir etkinlik alır. Erken bitiş iki isteğin ardından yineleyiciyi kapatır.",
        "http-cache-workshop": "Şekil 6.36. Aynı etkinlik adresinde tarayıcı saklanan yanıtı kullanabilir, doğrulayabilir veya yeni yanıtı alabilir.",
        "timing-workshop": "Şekil 6.40. Zamanlayıcı yanıt beklenirken veya kısa dilimlerin arasında çalışabilir. Tek uzun görev zamanlayıcıyı son ana kadar geciktirir. Süreler şematiktir.",
        "panel-order": "Şekil 6.43. Kaynaklardan biri hâlâ beklenirken ortadaki sütunu inceleyin. Her satır ayrı bir denemeyi gösterir.",
        "clinic-response-paths": "Şekil 6.47. Yönlendirme zinciri ve doğrudan HTML yanıtı 200 durumuyla HTML getirir. Her yolu soldan sağa okuyun.",
        "accessible-async-state": "Şekil 6.10. Bir istek algılanabilir busy, başarı, boş veya hata durumlarına ilerlerken odak kullanıcının denetiminde kalır.",
        "storage-reliability-boundaries": "Şekil 6.11. Depolama kapsamı, kota, saklama ve yetki birbirinden bağımsız garantilerdir ve ayrı değerlendirilmelidir.",
        "module-graph-resolution": "Şekil 7.1. Tarayıcı giriş modülü sınır ve alan modüllerini içe aktarır; paylaşılan türler çalışma zamanı değerine dönüşmeden ilişkileri belgeler.",
        "native-module-phases": "Şekil 7.15. Modül grafiğini getirmeden değerlendirmeye kadar soldan sağa izleyin. Her aşama sonraki aşamaya veri sağlar.",
        "checked-js-paths": "Şekil 7.21. TypeScript kaynak koddaki çağrıyı denetler. Tarayıcıda alan okuyucusu ve model gerçek veriyi doğrular.",
        "deployment-base": "Şekil 7.26. İki sunucu da belgeyi /campus/ altında sunar. Taban yolu eşleşen derleme giriş modülünü yayımlandığı adresten ister.",
        "server-request-flow": "Şekil 8.1. Etkinlik, ortam türü denetimi, JSON ayrıştırma ve alan doğrulaması başarılı olduğunda kaydedilir.",
        "module-specifier-resolution": "Şekil 7.2. Göreli, köke göreli, mutlak ve yalın belirticiler farklı çözümleme kanıtları gerektirir.",
        "package-lock-install": "Şekil 7.3. Bildirim gereksinimleri açıklar, kilit dosyası tam çözümlemeyi kaydeder ve npm kurulu bağımlılık ağacını üretir.",
        "dependency-trust-gate": "Şekil 7.4. Bir bağımlılık projeye girmeden önce gereklilik, bakım, sahiplik, lisans, güvenlik bildirimi ve kilit dosyası incelemesinden geçmelidir.",
        "toolchain-evidence-lanes": "Şekil 7.5. Biçimleme, lint, tür denetimi, test, derleme ve tarayıcı incelemesi tek bir evrensel kanıt değil, birbirini tamamlayan kanıtlar sağlar.",
        "vite-dev-build": "Şekil 7.6. Vite geliştirmede hızlı geri bildirim için dönüştürülmüş modülleri sunar; üretim için ayrıca eniyilenmiş statik varlıklar üretir.",
        "typescript-erasure": "Şekil 7.7. TypeScript kaynağı çözümler, yalnız tür olan sözdizimi silinir ve tarayıcı üretilen JavaScript'i çalıştırır.",
        "discriminated-union": "Şekil 7.8. Ayırt edici alan tek bir yasal yükleme durumuna daraltır ve eksik durumları kapsamlı denetimde görünür kılar.",
        "unknown-validation-boundary": "Şekil 7.9. Dış JSON, çalışma zamanı doğrulaması uygulama sözleşmesini kanıtlayana kadar unknown olarak kalır.",
    }

    turkish_labels = {
        "1  EDIT": "1  DÜZENLE", "2  SAVE": "2  KAYDET", "3  RUN": "3  ÇALIŞTIR",
        "4  CHECK": "4  DENETLE", "5  RECORD": "5  BELGELE",
        "write to disk": "diske yaz", "read output": "çıktıyı oku", "Git commit": "Git kaydı",
        "One repeatable feedback loop": "Tekrarlanabilir deneme döngüsü",
        "A changed prediction begins another cycle; saving and observing are separate actions.": "Yeni tahminde yeniden deneyin. Dosyayı kaydetme ve çıktıyı okuma ayrı adımlardır.",
        "SAVED SOURCE FILE": "KAYDEDİLMİŞ KAYNAK", "SHELL + NODE.JS": "KABUK + NODE.JS",
        "TERMINAL OUTPUT": "TERMİNAL ÇIKTISI", "Node.js reads the named file": "Node.js dosyayı okur",
        "and evaluates its statements": "ve deyimleri yürütür",
        "observable runtime evidence": "çalıştırma kanıtı", "not another source line": "terminaldeki sonuç",
        "Edit and save the file first; typing a command asks a runtime to read that saved version.": "Kaydedilen dosya, komutla başlatılan ortamda çalışır.",
        "1  REQUEST": "1  İSTE", "2  PARSE": "2  AYRIŞTIR", "3  REQUEST": "3  İSTE",
        "4  EXECUTE": "4  YÜRÜT", "5  OBSERVE": "5  GÖZLE",
        "find <script src>": "<script src> bulunur", "JavaScript engine": "JavaScript motoru",
        "Console messages": "Console iletileri",
        "The browser performs two file requests before output exists": "Çıktıdan önce tarayıcı iki dosya ister",
        "A 404 at step 3 prevents steps 4 and 5; inspect Network before changing JavaScript logic.": "3. adımda 404 oluşursa betik çalışmaz. Network panelinde yolu denetleyin.",
        "ORIENTATION PATHS": "İLK ÇALIŞTIRMA YOLLARI",
        "CONTINUING CAMPUS HUB PATH": "CAMPUS HUB UYGULAMASI",
        "Node.js runtime": "Node.js ortamı", "Terminal output": "Terminal çıktısı", "node command": "node komutu",
        "Browser Console": "Tarayıcı Console paneli", "script src request": "betik isteği", "executes": "yürütür",
        "events.js module": "events.js modülü", "Page + tests": "Sayfa ve sınamalar", "exports results": "sonuç üretir",
        "The similar filenames mark learning stages; each arrow labels the dependency that starts the next step.": "Oklar, her aşamayı başlatan bağımlılığı gösterir.",
        "ECMAScript language": "ECMAScript dili", "Browser host": "Tarayıcı ortamı", "Node.js host": "Node.js ortamı",
        "document, events, storage": "belge, olaylar, depolama", "process, files, server APIs": "süreç, dosya, sunucu",
        "values - operators - control flow - functions - arrays - objects": "değerler, işleçler, kontrol akışı, işlevler, diziler ve nesneler",
        "Evaluate the expression -> produce 18 -> bind the name remaining": "İfadeyi değerlendir → 18 elde et → remaining adına bağla",
        "BRANCH: test in order; run one path": "DAL: koşulları sırayla sına ve bir yol seç",
        "true branch": "doğru dalı", "false branch": "yanlış dalı", "test next condition": "sonraki koşulu sına",
        "LOOP: choose from the controlling information": "DÖNGÜ: denetim kuralına göre seç",
        "each value?": "her değer mi?", "need index?": "dizin gerekli mi?", "test first?": "önce sına mı?", "run once?": "en az bir tur mu?",
        "Every loop still needs progress toward an exit; for...in is for enumerable object keys.": "Her döngü çıkışa doğru ilerler. for...in sayılabilir anahtarları gezer.",
        "ONE CALL FRAME": "BİR ÇAĞRI ÇERÇEVESİ", "argument: events[0]": "argüman: events[0]",
        "parameter event + body": "event parametresi ve gövde", "return: 18": "dönüş: 18", "or throw Error": "veya Error hatası",
        "bind input": "girdiyi bağla", "CALL-SITE FORMS": "ÇAĞRI BİÇİMLERİ", "direct fn(x)": "doğrudan fn(x)",
        "method obj.fn(x)": "yöntem obj.fn(x)", "callback map(fn)": "geri çağrı map(fn)", "construct new C(x)": "kurucu new C(x)",
        "first index = 0": "ilk dizin = 0", "last index = length - 1 = 2": "son dizin = length - 1 = 2",
        "SOURCE ARRAY": "KAYNAK DİZİ", "3 event objects": "3 etkinlik nesnesi",
        "2 event objects": "2 etkinlik nesnesi", "2 strings": "2 dizge",
        "Value shape changes at each named stage": "Her aşama farklı biçimde bir değer üretir",
        "filter may change count; map preserves count and changes each selected value": "filter sayıyı değiştirebilir. map sayıyı koruyup değerleri dönüştürür.",
        "Both operations return new arrays; neither deeply copies the event objects.": "İki işlem de yeni dizi üretir. İç nesne başvuruları paylaşılabilir.",
        "Primitive assignment": "İlkel değer ataması", "Object assignment": "Nesne başvurusu ataması",
        "one event object": "tek etkinlik nesnesi",
        "Later reassignment does not change the other number.": "Bir adı yeniden atamak diğer sayıyı değiştirmez.",
        "Mutation through either binding is visible through both.": "Her iki adla da güncel nesne okunabilir.",
        "Observe": "Gözle", "Read error": "Hatayı oku", "Locate frame": "Çağrıyı bul",
        "Inspect values": "Değerleri incele", "Repair": "Düzelt", "Retest": "Tekrar sına",
        "Stop at the first violated contract; a later symptom may be only a consequence.": "İlk bozulan kuralı bulun. Sonraki belirtiler bu hatadan kaynaklanabilir.",
        "ACTIVE CALL STACK": "ETKİN ÇAĞRI YIĞINI", "RETURNED CLOSURE": "DÖNDÜRÜLEN KAPANIŞ",
        "module body": "modül gövdesi", "return removes the top frame": "dönüş, üst çağrıyı kaldırır",
        "returned function": "döndürülen işlev", "count binding": "count bağlaması",
        "later calls still reach count": "sonraki çağrı count değerini okur",
        "event object": "etkinlik nesnesi", "own: title, capacity": "kendi: title, capacity",
        "inherited: describe()": "miras alınan: describe()", "shared base methods": "paylaşılan yöntemler",
        "lookup ends": "arama biter", "Lookup for event.describe": "event.describe özelliğini arama",
        "Stop at the first matching property; an own property can shadow an inherited one.": "İlk eşleşmede durun. Nesnenin kendi özelliği prototipteki özelliği gölgeleyebilir.",
        "imports": "içe aktarır", "domain logic has no interface import": "model arayüzü içe aktarmaz",
        "HTML source": "HTML kaynağı", "characters on disk": "diskteki karakterler",
        "Live DOM tree": "Canlı DOM ağacı", "objects in memory": "bellekteki nesneler",
        "Rendered page": "Çizilmiş sayfa", "pixels and controls": "pikseller ve denetimler",
        "A DOM mutation changes memory and rendering, not the saved source file": "DOM değişikliği belleği ve çizimi değiştirir; kayıtlı kaynak dosyayı değiştirmez",
        "Element": "Element", "Text": "Text", "HTMLElement": "HTMLElement",
        "Untrusted string": "Güvenilmeyen dize", "Text node": "Metin düğümü", "HTML parser": "HTML ayrıştırıcısı",
        "requires trusted/sanitized markup": "güvenilir veya arındırılmış işaretleme gerekir",
        "User input": "Kullanıcı girdisi", "Event handler": "Olay işleyicisi", "New state": "Yeni durum", "render() / DOM": "render() / DOM",
        "The updated interface enables the next observable interaction": "Güncel arayüz sonraki gözlenebilir etkileşimi mümkün kılar",
        "window / document": "window / document", "event list": "etkinlik listesi", "button target": "düğme hedefi",
        "CAPTURE down": "YAKALAMA aşağı", "BUBBLE up": "KABARCIKLANMA yukarı",
        "Stable #event-list listener": "Kararlı #event-list dinleyicisi", "closest() identifies the matching control after the click bubbles": "Tıklama kabarcıklanınca closest() eşleşen denetimi bulur",
        "Named controls": "Adlandırılmış denetimler", "Native constraints": "Yerel kısıtlar", "JS enhancement": "JS iyileştirmesi", "Server validation": "Sunucu doğrulaması",
        "Helpful client feedback": "Yararlı istemci geri bildirimi", "The server still enforces authorization, data rules, and business rules": "Sunucu yetki, veri ve iş kurallarını yine uygular",
        "READ": "OKU", "geometry and current state": "geometri ve güncel durum", "DECIDE": "KARAR VER", "ordinary JavaScript data": "sıradan JavaScript verisi", "WRITE": "YAZ", "classes, text, and nodes": "sınıflar, metin ve düğümler",
        "Measure first; optimize only an observed interaction cost": "Önce ölçün; yalnızca gözlenen etkileşim maliyetini iyileştirin",
        "User event": "Kullanıcı olayı", "State + render": "Durum + çizim", "DOM changes": "DOM değişiklikleri", "One later callback receives the queued record batch": "Daha sonraki tek geri çağrı kuyruktaki kayıtları toplu alır",
        "Light DOM child": "Light DOM çocuğu", "Internal button": "Dahili düğme", "Shadow tree styles + structure": "Gölge ağacı stilleri + yapı", "SHADOW HOST": "SHADOW HOST", "composed event crosses; target may be retargeted": "composed olay geçer; hedef yeniden ayarlanabilir",
        "Call stack": "Çağrı yığını", "Browser facilities": "Tarayıcı olanakları", "Microtasks": "Microtask kuyruğu", "Tasks": "Task kuyrukları", "render opportunity": "çizim fırsatı",
        "adopts another promise": "başka promise'i benimser", "Caller continues": "Çağıran devam eder", "Async function": "Async işlev", "await pending promise": "await: bekleyen promise", "Resume as microtask": "Microtask olarak sürdür",
        "Request": "İstek", "Response": "Yanıt", "Decode body": "Gövdeyi çöz", "Validate data": "Veriyi doğrula", "UI state": "Arayüz durumu", "Render": "Çiz",
        "Transport": "Aktarım", "HTTP status": "HTTP durumu", "Representation": "Temsil", "Data contract": "Veri sözleşmesi", "Application": "Uygulama",
        "Request 1": "İstek 1", "Request 2": "İstek 2", "abort old": "eskiyi iptal et", "latest guard": "en-son koruması", "Only current result renders": "Yalnız güncel sonuç çizilir",
        "Page origin": "Sayfa origin'i", "OPTIONS preflight": "OPTIONS preflight", "Server permission": "Sunucu izni", "Actual request": "Gerçek istek", "Readable response": "Okunabilir yanıt",
        "Memory": "Bellek", "this page lifetime": "bu sayfanın ömrü", "tab session": "sekme oturumu", "origin persistence": "origin kalıcılığı", "large structured data": "büyük yapılı veri",
        "Response body stream": "Response gövde stream'i", "clone before reading": "okumadan önce clone", "Consumer A: json()": "Tüketici A: json()", "Consumer B: text()": "Tüketici B: text()", "bodyUsed = true": "bodyUsed = true",
        "Start request": "İsteği başlat", "busy + status": "busy + status", "success": "başarı", "empty": "boş", "error": "hata", "FOCUS": "ODAK",
        "SCOPE": "KAPSAM", "who can see it?": "kim görebilir?", "QUOTA": "KOTA", "how much fits?": "ne kadar sığar?", "RETENTION": "SAKLAMA", "may it be evicted?": "silinebilir mi?", "AUTHORITY": "YETKİ", "may it be trusted?": "güvenilebilir mi?",
        "Browser entry": "Tarayıcı girişi", "Runtime validator": "Çalışma zamanı doğrulayıcısı", "Domain operations": "Alan işlemleri", "Shared types": "Paylaşılan türler",
        "relative URL": "göreli URL", "root-relative URL": "köke göreli URL", "absolute URL": "mutlak URL", "bare name": "yalın ad", "Browser URL resolver": "Tarayıcı URL çözümleyicisi", "import map / tool": "import map / araç",
        "package.json": "package.json", "declared ranges + scripts": "tanımlı aralıklar + komutlar", "package-lock.json": "package-lock.json", "exact graph + integrity": "tam grafik + bütünlük", "node_modules": "node_modules", "generated install tree": "üretilmiş kurulum ağacı",
        "Need": "Gereklilik", "Maintenance": "Bakım", "Ownership": "Sahiplik", "License": "Lisans", "Advisories": "Güvenlik bildirimleri", "Lockfile diff": "Kilit dosyası farkı", "ADMIT / REJECT": "KABUL / RED",
        "Format": "Biçim", "Lint": "Lint", "Types": "Türler", "Tests": "Testler", "Build": "Derleme", "Browser": "Tarayıcı", "different claims": "farklı iddialar",
        "Source modules": "Kaynak modüller", "Vite dev server": "Vite geliştirme sunucusu", "HMR + source maps": "HMR + kaynak haritaları", "Production build": "Üretim derlemesi", "optimized dist assets": "eniyilenmiş dist varlıkları",
        "TypeScript source": "TypeScript kaynağı", "Static checker": "Statik denetleyici", "Erase types / transform": "Türleri sil / dönüştür", "JavaScript": "JavaScript", "Browser runtime": "Tarayıcı çalışma zamanı",
        "loading": "yükleniyor", "ready + events": "hazır + etkinlikler", "empty": "boş", "error + message": "hata + ileti", "switch on kind": "kind alanına göre switch", "never check": "never denetimi",
        "HTTP bytes": "HTTP baytları", "JSON parse": "JSON ayrıştır", "unknown value": "unknown değer", "runtime guard": "çalışma zamanı koruyucusu", "EventRecord[]": "EventRecord[]", "domain + view": "alan + görünüm",
    }

    def __init__(self, kind: str, width: float, language: str = "en"):
        super().__init__()
        self.kind = kind
        self.width = width
        self.language = language
        heights_mm = {
            "protocol-stack": 74,
            "terminal-directory-rescue": 82,
            "two-terminal-model": 82,
            "server-browser-evidence": 76,
            "network-panel": 86,
            "enoent-diagnosis": 78,
            "javascript-runtime-map": 76,
            "html-edit-preview-workflow": 76,
            "css-rule-anatomy": 70,
            "selector-matching": 72,
            "logical-axes": 72,
            "rem-em-scale": 78,
            "container-query": 74,
            "css-devtools-evidence": 70,
            "javascript-host-boundary": 72,
            "javascript-first-run-workflow": 70,
            "javascript-source-command-output": 78,
            "browser-javascript-load-path": 76,
            "javascript-four-file-map": 88,
            "javascript-control-flow": 94,
            "function-call-boundary": 86,
            "javascript-array-indexes": 78,
            "javascript-array-pipeline": 76,
            "value-reference-identity": 76,
            "javascript-debugging": 72,
            "javascript-call-stack-closure": 78,
            "javascript-prototype-chain": 74,
            "javascript-module-graph": 72,
            "javascript-loop-trace": 93,
            "javascript-index-workflow": 92,
            "javascript-state-identity": 71,
            "javascript-schedule-flow": 83,
            "javascript-import-flow": 77,
            "javascript-room-pattern": 76,
            "javascript-live-import": 74,
            "javascript-programme-tree": 90,
            "javascript-price-flow": 69,
            "javascript-ledger-flow": 69,
            "javascript-ranking-tie": 79,
            "javascript-roster-overlap": 88,
            "javascript-preview-cause": 83,
            "javascript-deadline-boundary": 70,
            "javascript-loop-closure": 78,
            "javascript-seat-cache": 91,
            "javascript-room-grouping": 95,
            "javascript-room-lookup": 89,
            "javascript-clock-transition": 92,
            "javascript-event-edit": 83,
            "javascript-title-length": 87,
            "javascript-text-replacement": 88,
            "javascript-module-order": 110,
            "dom-source-live-tree": 74,
            "dom-interface-map": 72,
            "safe-dom-content": 72,
            "state-render-loop": 74,
            "event-propagation": 76,
            "event-delegation": 72,
            "form-submit-validation": 76,
            "dom-read-decide-write": 72,
            "mutation-observer-batch": 76,
            "shadow-dom-boundary": 82,
            "dom-focus-restoration": 75,
            "form-reset-order": 67,
            "async-event-loop": 80,
            "promise-states": 72,
            "async-await-suspension": 74,
            "fetch-pipeline": 74,
            "async-failure-boundaries": 78,
            "async-cancellation-race": 76,
            "cors-preflight": 78,
            "browser-storage-scopes": 78,
            "fetch-body-lifecycle": 76,
            "response-workshop-gate": 76,
            "two-tab-storage-flow": 62,
            "retry-workshop-gate": 72,
            "response-ownership-order": 73,
            "ndjson-record-boundaries": 74,
            "concurrency-admission": 72,
            "pagination-demand": 73,
            "http-cache-workshop": 79,
            "timing-workshop": 94,
            "panel-order": 89,
            "clinic-response-paths": 82,
            "accessible-async-state": 80,
            "storage-reliability-boundaries": 78,
            "module-graph-resolution": 78,
            "native-module-phases": 68,
            "checked-js-paths": 84,
            "deployment-base": 80,
            "server-request-flow": 90,
            "module-specifier-resolution": 80,
            "package-lock-install": 78,
            "dependency-trust-gate": 84,
            "toolchain-evidence-lanes": 78,
            "vite-dev-build": 80,
            "typescript-erasure": 78,
            "discriminated-union": 82,
            "unknown-validation-boundary": 78,
        }
        self.height = heights_mm.get(kind, 62) * mm

    def _box(self, canvas, x, y, w, h, label, fill=PALE_BLUE, stroke=BLUE, size=7.4):
        canvas.setFillColor(fill)
        canvas.setStrokeColor(stroke)
        canvas.setLineWidth(0.8)
        canvas.roundRect(x, y, w, h, 2.2 * mm, fill=1, stroke=1)
        canvas.setFillColor(INK)
        canvas.setFont("BookSans-Bold", size)
        canvas.drawCentredString(x + w / 2, y + h / 2 - 2.3, self._t(label))

    def _t(self, label: str) -> str:
        if self.language == "tr":
            if label.startswith("Card ") and label.endswith(": Save button"):
                number = label.split()[1].rstrip(":")
                return f"Kart {number}: Kaydet düğmesi"
            if label.startswith("Record "):
                return "Kayıt " + label.split()[-1]
            return self.turkish_labels.get(label, label)
        return label

    def _arrow(self, canvas, x1, y1, x2, y2, color=TEAL):
        """Draw a directionally correct arrow, including on diagonal paths."""
        dx = x2 - x1
        dy = y2 - y1
        length = math.hypot(dx, dy)
        if length == 0:
            return
        ux, uy = dx / length, dy / length
        px, py = -uy, ux
        head_length = 2.7 * mm
        head_half_width = 1.35 * mm
        base_x = x2 - ux * head_length
        base_y = y2 - uy * head_length
        canvas.setStrokeColor(color)
        canvas.setLineWidth(1.1)
        canvas.setLineCap(1)
        canvas.setLineJoin(1)
        canvas.line(x1, y1, x2, y2)
        canvas.line(base_x + px * head_half_width, base_y + py * head_half_width, x2, y2)
        canvas.line(base_x - px * head_half_width, base_y - py * head_half_width, x2, y2)

    def _horizontal_layout(self, widths_mm, left_mm=6, right_mm=6):
        """Return x positions whose boxes fit exactly within the figure interior."""
        widths = [value * mm for value in widths_mm]
        available = self.width - (left_mm + right_mm) * mm - sum(widths)
        gap = available / max(1, len(widths) - 1)
        if gap < 1.5 * mm:
            raise ValueError(f"Figure {self.kind!r} has insufficient horizontal space")
        positions = []
        cursor = left_mm * mm
        for width in widths:
            positions.append(cursor)
            cursor += width + gap
        return positions, widths

    def _terminal_window(self, c, x, y, w, h, title, lines, accent=TEAL):
        c.setFillColor(HexColor("#101827")); c.setStrokeColor(accent); c.setLineWidth(0.9)
        c.roundRect(x, y, w, h, 2 * mm, fill=1, stroke=1)
        c.setFillColor(accent); c.roundRect(x, y + h - 8 * mm, w, 8 * mm, 2 * mm, fill=1, stroke=0)
        c.rect(x, y + h - 8 * mm, w, 4 * mm, fill=1, stroke=0)
        c.setFillColor(WHITE); c.setFont("BookSans-Bold", 6.5)
        c.drawString(x + 3 * mm, y + h - 5.2 * mm, title)
        c.setFont("BookMono", 5.35)
        line_y = y + h - 12 * mm
        for line in lines:
            c.setFillColor(HexColor("#B9F4E8") if line.startswith(">") else WHITE)
            c.drawString(x + 3 * mm, line_y, line)
            line_y -= 4.2 * mm

    def _flow_boxes(self, c, labels, y=34, widths=None, note=None):
        if widths is None:
            widths = [max(20, 142 / len(labels))] * len(labels)
        positions, box_widths = self._horizontal_layout(widths)
        for index, (x, width, label) in enumerate(zip(positions, box_widths, labels)):
            self._box(c, x, y * mm, width, 18 * mm, label, fill=PALE_TEAL if index % 2 else PALE_BLUE, size=6.4)
            if index < len(labels) - 1:
                self._arrow(c, x + width + 1 * mm, (y + 9) * mm, positions[index + 1] - 1 * mm, (y + 9) * mm)
        if note:
            c.setFillColor(MUTED); c.setFont("BookSans", 6.2)
            c.drawCentredString(self.width / 2, (y - 7) * mm, self._t(note))

    def _draw_module_graph_resolution(self, c):
        top_w = 38 * mm; top_x = (self.width - top_w) / 2
        self._box(c, top_x, 52 * mm, top_w, 16 * mm, "Browser entry")
        positions, widths = self._horizontal_layout([40, 40, 40])
        for x, w, label in zip(positions, widths, ["Runtime validator", "Domain operations", "Shared types"]):
            self._box(c, x, 24 * mm, w, 16 * mm, label, fill=PALE_TEAL, size=6.2)
            self._arrow(c, top_x + top_w / 2, 51 * mm, x + w / 2, 41 * mm)

    def _draw_module_specifier_resolution(self, c):
        self._flow_boxes(c, ["relative URL", "root-relative URL", "absolute URL", "bare name"], y=45, widths=[32, 34, 32, 28])
        self._box(c, 16 * mm, 20 * mm, 54 * mm, 15 * mm, "Browser URL resolver", fill=PALE_GOLD, size=6.2)
        self._box(c, self.width - 70 * mm, 20 * mm, 54 * mm, 15 * mm, "import map / tool", fill=PALE_GOLD, size=6.2)

    def _draw_package_lock_install(self, c):
        self._flow_boxes(c, ["package.json", "package-lock.json", "node_modules"], y=38, widths=[40, 44, 42])
        for x, label in [(25, "declared ranges + scripts"), (78, "exact graph + integrity"), (132, "generated install tree")]:
            c.setFillColor(MUTED); c.setFont("BookSans", 5.6); c.drawCentredString(x * mm, 27 * mm, self._t(label))

    def _draw_dependency_trust_gate(self, c):
        labels = ["Need", "Maintenance", "Ownership", "License", "Advisories", "Lockfile diff"]
        positions, widths = self._horizontal_layout([21] * 6)
        for x, w, label in zip(positions, widths, labels): self._box(c, x, 45 * mm, w, 15 * mm, label, size=5.7)
        self._box(c, (self.width - 50 * mm) / 2, 20 * mm, 50 * mm, 16 * mm, "ADMIT / REJECT", fill=PALE_GOLD)
        for x, w in zip(positions, widths): self._arrow(c, x + w / 2, 44 * mm, self.width / 2, 37 * mm)

    def _draw_toolchain_evidence_lanes(self, c):
        self._flow_boxes(c, ["Format", "Lint", "Types", "Tests", "Build", "Browser"], y=41, widths=[20] * 6, note="different claims")

    def _draw_vite_dev_build(self, c):
        self._box(c, 7 * mm, 48 * mm, 38 * mm, 16 * mm, "Source modules")
        self._box(c, 62 * mm, 48 * mm, 45 * mm, 16 * mm, "Vite dev server", fill=PALE_TEAL)
        self._box(c, 124 * mm, 48 * mm, 38 * mm, 16 * mm, "Browser runtime")
        self._arrow(c, 46 * mm, 56 * mm, 61 * mm, 56 * mm); self._arrow(c, 108 * mm, 56 * mm, 123 * mm, 56 * mm)
        self._box(c, 62 * mm, 20 * mm, 45 * mm, 16 * mm, "Production build", fill=PALE_GOLD)
        self._box(c, 124 * mm, 20 * mm, 38 * mm, 16 * mm, "optimized dist assets", fill=PALE_GOLD, size=5.7)
        self._arrow(c, 45 * mm, 50 * mm, 61 * mm, 28 * mm); self._arrow(c, 108 * mm, 28 * mm, 123 * mm, 28 * mm)

    def _draw_typescript_erasure(self, c):
        self._flow_boxes(c, ["TypeScript source", "Static checker", "Erase types / transform", "JavaScript", "Browser runtime"], y=36, widths=[29, 29, 36, 24, 30])

    def _draw_discriminated_union(self, c):
        self._box(c, 7 * mm, 52 * mm, 40 * mm, 16 * mm, "switch on kind")
        positions, widths = self._horizontal_layout([30, 34, 28, 34])
        for x, w, label in zip(positions, widths, ["loading", "ready + events", "empty", "error + message"]):
            self._box(c, x, 28 * mm, w, 15 * mm, label, fill=PALE_TEAL, size=5.9)
            self._arrow(c, 27 * mm, 51 * mm, x + w / 2, 44 * mm)
        self._box(c, self.width - 42 * mm, 52 * mm, 35 * mm, 16 * mm, "never check", fill=PALE_GOLD)

    def _draw_unknown_validation_boundary(self, c):
        self._flow_boxes(c, ["HTTP bytes", "JSON parse", "unknown value", "runtime guard", "EventRecord[]", "domain + view"], y=39, widths=[20, 20, 23, 25, 24, 25])

    def draw(self) -> None:
        canvas = self.canv
        canvas.setFillColor(HexColor("#F8FBFC"))
        canvas.setStrokeColor(RULE)
        canvas.roundRect(0, 8 * mm, self.width, self.height - 8 * mm, 3 * mm, fill=1, stroke=1)
        getattr(self, f"_draw_{self.kind.replace('-', '_')}")(canvas)
        caption = self.turkish_captions.get(self.kind, self.captions[self.kind]) if self.language == "tr" else self.captions[self.kind]
        caption_style = ParagraphStyle(
            "FigureCaptionInside",
            fontName="BookSans-Italic",
            fontSize=5.8,
            leading=6.7,
            textColor=MUTED,
        )
        caption_flowable = Paragraph(html.escape(caption), caption_style)
        caption_width = self.width - 8 * mm
        _, caption_height = caption_flowable.wrap(caption_width, 7 * mm)
        caption_flowable.drawOn(canvas, 4 * mm, max(0.7 * mm, 7.2 * mm - caption_height))

    def _draw_terminal_directory_rescue(self, c):
        panel_w = (self.width - 18 * mm) / 2
        self._terminal_window(
            c, 5 * mm, 20 * mm, panel_w, 47 * mm, "EXAMPLE WRONG DIRECTORY - npm FAILS",
            [
                r"C:\Users\Student>npm run serve:week01",
                "npm error code ENOENT",
                r"npm error path C:\Users\Student\package.json",
                "Meaning: npm looked here; package.json is absent.",
            ],
            accent=HexColor("#B85C4A"),
        )
        right_x = 13 * mm + panel_w
        self._terminal_window(
            c, right_x, 20 * mm, panel_w, 47 * mm, "CORRECT ROOT - VERIFY BEFORE RUNNING",
            [
                "> cd /d C:\\Users\\Student\\Documents\\GitHub\\",
                r"  web-programming-coursework-2026_Fall-12345678",
                r"> dir package.json",
                "  package.json",
                r"> npm run serve:week01",
            ],
            accent=HexColor("#23866B"),
        )
        self._arrow(c, 5 * mm + panel_w, 43 * mm, right_x - 1 * mm, 43 * mm)
        c.setFillColor(PALE_GOLD); c.setStrokeColor(HexColor("#B06A2F"))
        c.roundRect(22 * mm, 11 * mm, self.width - 44 * mm, 6 * mm, 1 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.2)
        c.drawCentredString(self.width / 2, 13 * mm, "Rule: see package.json before running an npm project command")

    def _draw_javascript_runtime_map(self, c):
        language_x = 47 * mm
        language_w = self.width - 94 * mm
        self._box(
            c, language_x, 59 * mm, language_w, 10 * mm,
            "JAVASCRIPT (ECMASCRIPT) LANGUAGE", fill=PALE_GOLD,
            stroke=HexColor("#B06A2F"), size=7.1,
        )
        browser_x = 7 * mm
        node_x = self.width - 77 * mm
        panel_w = 70 * mm
        c.setFillColor(PALE_BLUE); c.setStrokeColor(BLUE); c.setLineWidth(0.8)
        c.roundRect(browser_x, 25 * mm, panel_w, 25 * mm, 2.2 * mm, fill=1, stroke=1)
        c.setFillColor(PALE_TEAL); c.setStrokeColor(TEAL)
        c.roundRect(node_x, 25 * mm, panel_w, 25 * mm, 2.2 * mm, fill=1, stroke=1)
        self._arrow(c, language_x + 12 * mm, 59 * mm, browser_x + panel_w / 2, 51 * mm, color=BLUE)
        self._arrow(c, language_x + language_w - 12 * mm, 59 * mm, node_x + panel_w / 2, 51 * mm, color=TEAL)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 7.2)
        c.drawCentredString(browser_x + panel_w / 2, 44 * mm, "BROWSER RUNTIME")
        c.drawCentredString(node_x + panel_w / 2, 44 * mm, "NODE.JS RUNTIME")
        c.setFont("BookSans", 5.5)
        c.drawCentredString(browser_x + panel_w / 2, 36 * mm, "Host APIs: DOM, events, fetch, storage")
        c.drawCentredString(browser_x + panel_w / 2, 29 * mm, "Runs client-side code for a page")
        c.drawCentredString(node_x + panel_w / 2, 36 * mm, "Host APIs: files, process, HTTP server")
        c.drawCentredString(node_x + panel_w / 2, 29 * mm, "Runs tools and server-side code")
        c.setFillColor(PALE_TEAL); c.setStrokeColor(TEAL)
        c.roundRect(24 * mm, 12 * mm, self.width - 48 * mm, 7 * mm, 1.2 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.1)
        c.drawCentredString(self.width / 2, 14.5 * mm, "Shared language: values, variables, functions, arrays, objects, promises, and modules")

    def _draw_javascript_first_run_workflow(self, c):
        labels = [
            ("1  EDIT", "hello.js"),
            ("2  SAVE", "write to disk"),
            ("3  RUN", "node hello.js"),
            ("4  CHECK", "read output"),
            ("5  RECORD", "Git commit"),
        ]
        positions, widths = self._horizontal_layout([27, 27, 31, 27, 29], left_mm=5, right_mm=5)
        y = 32 * mm
        for index, ((title, detail), x, w) in enumerate(zip(labels, positions, widths)):
            fill = PALE_GOLD if index == 2 else (PALE_TEAL if index == 4 else PALE_BLUE)
            stroke = HexColor("#B06A2F") if index == 2 else (TEAL if index == 4 else BLUE)
            self._box(c, x, y, w, 18 * mm, title, fill=fill, stroke=stroke, size=6.7)
            c.setFillColor(MUTED); c.setFont("BookSans", 5.3)
            c.drawCentredString(x + w / 2, y + 4.1 * mm, self._t(detail))
            if index < len(labels) - 1:
                self._arrow(c, x + w + 1 * mm, y + 9 * mm, positions[index + 1] - 1 * mm, y + 9 * mm)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 7)
        c.drawCentredString(self.width / 2, 58 * mm, self._t("One repeatable feedback loop"))
        c.setFillColor(MUTED); c.setFont("BookSans", 5.8)
        c.drawCentredString(self.width / 2, 20 * mm, self._t("A changed prediction begins another cycle; saving and observing are separate actions."))

    def _draw_javascript_source_command_output(self, c):
        positions, widths = self._horizontal_layout([48, 51, 49], left_mm=6, right_mm=6)
        y = 25 * mm
        panels = [
            ("SAVED SOURCE FILE", ["hello.js", "const sum = 2 + 3;", "console.log(sum);"]),
            ("SHELL + NODE.JS", ["> node labs/week-04/hello.js", "Node.js reads the named file", "and evaluates its statements"]),
            ("TERMINAL OUTPUT", ["5", "observable runtime evidence", "not another source line"]),
        ]
        for index, ((title, lines), x, w) in enumerate(zip(panels, positions, widths)):
            c.setFillColor(WHITE); c.setStrokeColor(TEAL if index == 2 else BLUE)
            c.roundRect(x, y, w, 34 * mm, 2 * mm, fill=1, stroke=1)
            c.setFillColor(PALE_TEAL if index == 2 else PALE_BLUE)
            c.rect(x, y + 26 * mm, w, 8 * mm, fill=1, stroke=0)
            c.setFillColor(NAVY); c.setFont("BookSans-Bold", 6.2)
            c.drawCentredString(x + w / 2, y + 29 * mm, self._t(title))
            c.setFillColor(INK); c.setFont("BookMono" if index != 1 or lines[0].startswith(">") else "BookSans", 5.1)
            line_y = y + 19 * mm
            for line in lines:
                c.drawCentredString(x + w / 2, line_y, self._t(line))
                line_y -= 5.5 * mm
            if index < 2:
                self._arrow(c, x + w + 1 * mm, y + 17 * mm, positions[index + 1] - 1 * mm, y + 17 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.8)
        c.drawCentredString(self.width / 2, 15 * mm, self._t("Edit and save the file first; typing a command asks a runtime to read that saved version."))

    def _draw_browser_javascript_load_path(self, c):
        labels = [
            ("1  REQUEST", "hello-browser.html"),
            ("2  PARSE", "find <script src>"),
            ("3  REQUEST", "hello-browser.js"),
            ("4  EXECUTE", "JavaScript engine"),
            ("5  OBSERVE", "Console messages"),
        ]
        positions, widths = self._horizontal_layout([30, 30, 31, 30, 31], left_mm=4, right_mm=4)
        y = 31 * mm
        for index, ((title, detail), x, w) in enumerate(zip(labels, positions, widths)):
            fill = PALE_TEAL if index == 4 else (PALE_GOLD if index == 3 else PALE_BLUE)
            stroke = TEAL if index == 4 else (HexColor("#B06A2F") if index == 3 else BLUE)
            self._box(c, x, y, w, 18 * mm, title, fill=fill, stroke=stroke, size=6.2)
            c.setFillColor(MUTED); c.setFont("BookSans", 4.8)
            c.drawCentredString(x + w / 2, y + 4.1 * mm, self._t(detail))
            if index < len(labels) - 1:
                self._arrow(c, x + w + 0.7 * mm, y + 9 * mm, positions[index + 1] - 0.7 * mm, y + 9 * mm)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 7)
        c.drawCentredString(self.width / 2, 58 * mm, self._t("The browser performs two file requests before output exists"))
        c.setFillColor(MUTED); c.setFont("BookSans", 5.7)
        c.drawCentredString(self.width / 2, 19 * mm, self._t("A 404 at step 3 prevents steps 4 and 5; inspect Network before changing JavaScript logic."))

    def _draw_javascript_four_file_map(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.8)
        c.drawString(7 * mm, 75 * mm, self._t("ORIENTATION PATHS"))
        c.drawString(7 * mm, 38.5 * mm, self._t("CONTINUING CAMPUS HUB PATH"))

        self._box(c, 8 * mm, 57 * mm, 33 * mm, 12 * mm, "hello.js", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.0)
        self._box(c, 55 * mm, 57 * mm, 43 * mm, 12 * mm, "Node.js runtime", fill=PALE_TEAL, stroke=TEAL, size=5.9)
        self._box(c, 112 * mm, 57 * mm, 48 * mm, 12 * mm, "Terminal output", fill=WHITE, stroke=NAVY, size=5.9)
        self._arrow(c, 41 * mm, 63 * mm, 55 * mm, 63 * mm, color=HexColor("#B06A2F"))
        self._arrow(c, 98 * mm, 63 * mm, 112 * mm, 63 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 4.9)
        c.drawCentredString(48 * mm, 68.5 * mm, self._t("node command"))
        c.drawCentredString(105 * mm, 68.5 * mm, "console.log")

        self._box(c, 8 * mm, 43 * mm, 42 * mm, 10 * mm, "hello-browser.html", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        self._box(c, 64 * mm, 43 * mm, 42 * mm, 10 * mm, "hello-browser.js", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.5)
        self._box(c, 120 * mm, 43 * mm, 40 * mm, 10 * mm, "Browser Console", fill=WHITE, stroke=NAVY, size=5.5)
        self._arrow(c, 50 * mm, 48 * mm, 64 * mm, 48 * mm, color=BLUE)
        self._arrow(c, 106 * mm, 48 * mm, 120 * mm, 48 * mm, color=HexColor("#B06A2F"))
        c.setFillColor(MUTED); c.setFont("BookSans", 4.8)
        c.drawCentredString(57 * mm, 53 * mm, self._t("script src request"))
        c.drawCentredString(113 * mm, 53 * mm, self._t("executes"))

        self._box(c, 8 * mm, 23 * mm, 42 * mm, 12 * mm, "index.html", fill=PALE_BLUE, stroke=BLUE, size=6.0)
        self._box(c, 64 * mm, 23 * mm, 42 * mm, 12 * mm, "events.js module", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.7)
        self._box(c, 120 * mm, 23 * mm, 40 * mm, 12 * mm, "Page + tests", fill=PALE_TEAL, stroke=TEAL, size=5.8)
        self._arrow(c, 50 * mm, 29 * mm, 64 * mm, 29 * mm, color=BLUE)
        self._arrow(c, 106 * mm, 29 * mm, 120 * mm, 29 * mm, color=HexColor("#B06A2F"))
        c.setFillColor(MUTED); c.setFont("BookSans", 4.8)
        c.drawCentredString(57 * mm, 35 * mm, "type=module")
        c.drawCentredString(113 * mm, 35 * mm, self._t("exports results"))
        c.setFont("BookSans", 5.5)
        c.drawCentredString(self.width / 2, 15 * mm, self._t("The similar filenames mark learning stages; each arrow labels the dependency that starts the next step."))

    def _draw_two_terminal_model(self, c):
        panel_w = (self.width - 18 * mm) / 2
        self._terminal_window(
            c, 5 * mm, 22 * mm, panel_w, 49 * mm, "TERMINAL A - SERVER (LEAVE RUNNING)",
            [
                "> npm run serve:week01",
                "Serving ...\\labs\\week-01",
                "Open http://localhost:8000/",
                "Press Ctrl+C to stop.",
                "[No prompt: the server owns this terminal]",
            ],
            accent=TEAL,
        )
        right_x = 13 * mm + panel_w
        self._terminal_window(
            c, right_x, 22 * mm, panel_w, 49 * mm, "TERMINAL B - COMMANDS (AVAILABLE)",
            [
                r"> cd /d C:\...\coursework-Fall-12345678",
                "> git status",
                "On branch main",
                "> npm test",
                "Coursework setup verification passed.",
            ],
            accent=BLUE,
        )
        c.setFillColor(INK); c.setFont("BookSans", 6.2)
        c.drawCentredString(self.width / 2, 14 * mm, "They may be two Command Prompt windows or two VS Code terminal tabs; no special server-terminal app is installed.")

    def _draw_server_browser_evidence(self, c):
        terminal_w = 76 * mm
        self._terminal_window(
            c, 5 * mm, 19 * mm, terminal_w, 48 * mm, "SERVER TERMINAL - EXPECTED OUTPUT",
            [
                "> npm run serve:week01",
                "Serving C:\\...\\labs\\week-01",
                "Open http://localhost:8000/",
                "Press Ctrl+C to stop.",
            ],
            accent=TEAL,
        )
        bx = 88 * mm; bw = self.width - bx - 5 * mm
        c.setFillColor(WHITE); c.setStrokeColor(BLUE); c.roundRect(bx, 19 * mm, bw, 48 * mm, 2 * mm, fill=1, stroke=1)
        c.setFillColor(HexColor("#DFE8EF")); c.roundRect(bx, 57 * mm, bw, 10 * mm, 2 * mm, fill=1, stroke=0)
        c.setFillColor(WHITE); c.roundRect(bx + 5 * mm, 59.5 * mm, bw - 10 * mm, 5 * mm, 1 * mm, fill=1, stroke=0)
        c.setFillColor(INK); c.setFont("BookMono", 5.5); c.drawString(bx + 8 * mm, 61 * mm, "http://localhost:8000/")
        c.setFont("BookSans-Bold", 10); c.setFillColor(NAVY); c.drawString(bx + 8 * mm, 46 * mm, "Campus Hub setup check")
        c.setFont("BookSans", 7); c.setFillColor(INK)
        c.drawString(bx + 8 * mm, 38 * mm, "Week 1 starter received")
        c.drawString(bx + 8 * mm, 32 * mm, "through the local server")
        c.setFillColor(PALE_TEAL); c.setStrokeColor(TEAL); c.roundRect(bx + 8 * mm, 22 * mm, 36 * mm, 6 * mm, 1 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6); c.drawCentredString(bx + 26 * mm, 24 * mm, "PAGE RESPONDED")
        self._arrow(c, 82 * mm, 43 * mm, bx - 1 * mm, 43 * mm)

    def _draw_network_panel(self, c):
        x = 5 * mm; y = 18 * mm; w = self.width - 10 * mm; h = 59 * mm
        c.setFillColor(WHITE); c.setStrokeColor(NAVY); c.setLineWidth(0.9); c.roundRect(x, y, w, h, 2 * mm, fill=1, stroke=1)
        c.setFillColor(HexColor("#E8EDF2")); c.rect(x, y + h - 10 * mm, w, 10 * mm, fill=1, stroke=0)
        tabs = [("Elements", 9), ("Console", 34), ("Sources", 57), ("Network", 80)]
        c.setFont("BookSans-Bold", 6.2)
        for label, offset in tabs:
            c.setFillColor(BLUE if label == "Network" else MUTED)
            c.drawString(x + offset * mm, y + h - 6.3 * mm, label)
        c.setStrokeColor(BLUE); c.setLineWidth(1.4); c.line(x + 79 * mm, y + h - 8 * mm, x + 104 * mm, y + h - 8 * mm)
        c.setFillColor(PALE_GOLD); c.setStrokeColor(HexColor("#B06A2F")); c.roundRect(x + 111 * mm, y + h - 8 * mm, 42 * mm, 5.5 * mm, 1 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.7); c.drawCentredString(x + 132 * mm, y + h - 6.2 * mm, "2  Reload the page")
        c.setFillColor(PALE_BLUE); c.rect(x, y + 31 * mm, 69 * mm, 16 * mm, fill=1, stroke=0)
        c.setFillColor(NAVY); c.setFont("BookSans-Bold", 5.8)
        for label, px in [("Name", 4), ("Status", 32), ("Type", 48)]: c.drawString(x + px * mm, y + 43 * mm, label)
        c.setFillColor(INK); c.setFont("BookMono", 5.8)
        c.drawString(x + 4 * mm, y + 36 * mm, "localhost")
        c.drawString(x + 34 * mm, y + 36 * mm, "200")
        c.drawString(x + 49 * mm, y + 36 * mm, "document")
        c.setFillColor(PALE_GOLD); c.setStrokeColor(HexColor("#B06A2F")); c.roundRect(x + 3 * mm, y + 27 * mm, 55 * mm, 5.5 * mm, 1 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.7); c.drawCentredString(x + 30.5 * mm, y + 29 * mm, "3  Select the document row")
        dx = x + 73 * mm
        c.setFillColor(PALE_TEAL); c.rect(dx, y + 31 * mm, w - 73 * mm, 16 * mm, fill=1, stroke=0)
        c.setFillColor(NAVY); c.setFont("BookSans-Bold", 6); c.drawString(dx + 3 * mm, y + 43 * mm, "Headers   Preview   Response   Timing")
        c.setFillColor(INK); c.setFont("BookMono", 5.45)
        details = ["Request URL: http://localhost:8000/", "Request Method: GET", "Status Code: 200 OK", "Content-Type: text/html; charset=utf-8"]
        detail_y = y + 36 * mm
        for line in details:
            c.drawString(dx + 3 * mm, detail_y, line); detail_y -= 6 * mm
        c.setFillColor(PALE_GOLD); c.setStrokeColor(HexColor("#B06A2F")); c.roundRect(x + 3 * mm, y + 49 * mm, 52 * mm, 5.5 * mm, 1 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.7); c.drawCentredString(x + 29 * mm, y + 51 * mm, "1  Select Network")

    def _draw_enoent_diagnosis(self, c):
        c.setFillColor(HexColor("#FFF0EC")); c.setStrokeColor(HexColor("#B85C4A")); c.roundRect(5 * mm, 40 * mm, 55 * mm, 25 * mm, 2 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookMono", 5.4)
        c.drawString(8 * mm, 57 * mm, "npm error code ENOENT")
        c.drawString(8 * mm, 50 * mm, r"example: C:\Users\Student\package.json")
        c.setFont("BookSans-Bold", 6.2); c.drawString(8 * mm, 44 * mm, "Hypothetical: npm looked in the profile folder")
        steps = [("1 Show location", "cd"), ("2 Find project", "dir"), ("3 Enter root", "cd /d ..."), ("4 Prove file", "dir package.json"), ("5 Run script", "npm run ...")]
        positions, widths = self._horizontal_layout([27, 27, 28, 31, 29], left_mm=5, right_mm=5)
        for index, ((label, command), px, pw) in enumerate(zip(steps, positions, widths)):
            self._box(c, px, 19 * mm, pw, 15 * mm, label, fill=PALE_TEAL, stroke=TEAL, size=5.5)
            c.setFillColor(MUTED); c.setFont("BookMono", 4.9); c.drawCentredString(px + pw / 2, 22 * mm, command)
            if index < len(steps) - 1: self._arrow(c, px + pw, 26.5 * mm, positions[index + 1], 26.5 * mm)
        self._arrow(c, 60 * mm, 50 * mm, 83 * mm, 35 * mm, color=HexColor("#B85C4A"))
        c.setFillColor(INK); c.setFont("BookSans", 6.1)
        c.drawString(87 * mm, 54 * mm, "ENOENT means a required file or folder was not found.")
        c.drawString(87 * mm, 47 * mm, "It does not mean Node.js must be reinstalled.")

    def _draw_web_layers(self, c):
        self._box(c, 8 * mm, 22 * mm, 44 * mm, 22 * mm, "Internet", fill=HexColor("#DCEAF5"), stroke=NAVY, size=9)
        self._box(c, 63 * mm, 29 * mm, 38 * mm, 15 * mm, "World Wide Web", fill=PALE_TEAL, stroke=TEAL)
        self._box(c, 114 * mm, 35 * mm, 23 * mm, 10 * mm, "HTML")
        self._box(c, 141 * mm, 35 * mm, 23 * mm, 10 * mm, "CSS")
        self._box(c, 127.5 * mm, 20 * mm, 23 * mm, 10 * mm, "JavaScript")
        self._arrow(c, 52 * mm, 33 * mm, 63 * mm, 36 * mm)
        self._arrow(c, 101 * mm, 36 * mm, 114 * mm, 40 * mm)
        self._arrow(c, 101 * mm, 36 * mm, 127.5 * mm, 25 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.5)
        c.drawCentredString(30 * mm, 17 * mm, "Networks, routers, IP, transport")
        c.drawCentredString(82 * mm, 22 * mm, "URLs + HTTP + browsers")

    def _draw_url_anatomy(self, c):
        segments = [
            ("https://", "scheme", 22, NAVY), ("hub.campus.example", "host", 39, BLUE),
            (":8443", "port", 17, TEAL), ("/events", "path", 23, HexColor("#6B5CA5")),
            ("?limit=5", "query", 26, HexColor("#B06A2F")), ("#today", "fragment", 21, HexColor("#8C4663")),
        ]
        positions, widths = self._horizontal_layout([item[2] for item in segments], left_mm=6, right_mm=6)
        for (value, label, _width_mm, color), x, w in zip(segments, positions, widths):
            c.setFillColor(color); c.roundRect(x, 29 * mm, w, 11 * mm, 1.5 * mm, fill=1, stroke=0)
            c.setFillColor(WHITE); c.setFont("BookMono-Bold", 6.4); c.drawCentredString(x + w / 2, 34 * mm, value)
            c.setFillColor(INK); c.setFont("BookSans-Bold", 6.5); c.drawCentredString(x + w / 2, 23 * mm, label)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.4)
        c.drawString(6 * mm, 15 * mm, "Origin = scheme + host + port")
        c.drawRightString(self.width - 6 * mm, 15 * mm, "The fragment remains on the client")

    def _draw_protocol_stack(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.6)
        c.drawCentredString(47 * mm, 61 * mm, "Example A - HTTPS using HTTP/2")
        c.drawCentredString(123 * mm, 61 * mm, "Example B - HTTPS using HTTP/3")
        stacks = [
            (14 * mm, 66 * mm, ["HTML, CSS, JS, images", "HTTP/2", "TLS", "TCP", "IP", "Wi-Fi or Ethernet"]),
            (90 * mm, 66 * mm, ["HTML, CSS, JS, images", "HTTP/3", "QUIC (includes TLS)", "UDP", "IP", "Wi-Fi or Ethernet"]),
        ]
        fills = [NAVY, BLUE, TEAL, HexColor("#6B5CA5"), HexColor("#B06A2F"), HexColor("#167A55")]
        for x, width, labels in stacks:
            y = 54 * mm
            for label, fill in zip(labels, fills):
                c.setFillColor(fill); c.roundRect(x, y, width, 5.2 * mm, 1 * mm, fill=1, stroke=0)
                c.setFillColor(WHITE); c.setFont("BookSans-Bold", 5.6)
                c.drawCentredString(x + width / 2, y + 1.75 * mm, label)
                y -= 5.7 * mm
        c.setFillColor(PALE_GOLD); c.setStrokeColor(HexColor("#B06A2F")); c.setLineWidth(0.7)
        c.roundRect(25 * mm, 12 * mm, self.width - 50 * mm, 6 * mm, 1.2 * mm, fill=1, stroke=1)
        c.setFillColor(INK); c.setFont("BookSans", 5.8)
        c.drawCentredString(self.width / 2, 14 * mm, "DNS name lookup is a related, usually separate exchange performed before or when an address is needed.")

    def _draw_dns_resolution(self, c):
        labels = ["Browser", "Recursive resolver", "Root", "TLD", "Authoritative"]
        y = 31 * mm
        positions, widths = self._horizontal_layout([25, 36, 20, 20, 31], left_mm=5, right_mm=5)
        for label, x, width in zip(labels, positions, widths):
            self._box(c, x, y, width, 11 * mm, label, size=6.25)
        for index in range(len(labels) - 1):
            self._arrow(c, positions[index] + widths[index], y + 7 * mm, positions[index + 1], y + 7 * mm)
        self._arrow(c, positions[1], y + 2 * mm, positions[0] + widths[0], y + 2 * mm, color=BLUE)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.3)
        c.drawString(5 * mm, 19 * mm, "1. Ask for an address record")
        c.drawString(63 * mm, 19 * mm, "2. Follow referrals when no cached answer exists")
        c.drawString(5 * mm, 13 * mm, "3. Return the answer and cache it for its TTL")

    def _draw_http_exchange(self, c):
        self._box(c, 10 * mm, 27 * mm, 35 * mm, 18 * mm, "Browser client", fill=PALE_TEAL, stroke=TEAL)
        server_x = self.width - 45 * mm
        self._box(c, server_x, 27 * mm, 35 * mm, 18 * mm, "Web server", fill=PALE_BLUE, stroke=BLUE)
        self._arrow(c, 46 * mm, 40 * mm, server_x - 1 * mm, 40 * mm)
        self._arrow(c, server_x - 1 * mm, 29 * mm, 46 * mm, 29 * mm, color=BLUE)
        c.setFillColor(INK); c.setFont("BookMono", 6.3)
        c.drawCentredString(88 * mm, 44 * mm, "GET /events  Accept: text/html")
        c.drawCentredString(88 * mm, 23 * mm, "200 OK  Content-Type: text/html")
        c.setFont("BookSans", 6.4); c.setFillColor(MUTED)
        c.drawCentredString(88 * mm, 15 * mm, "Method and target express intent; status and fields describe the outcome.")

    def _draw_browser_pipeline(self, c):
        steps = ["Response bytes", "HTML -> DOM", "CSS -> styles", "Layout", "Paint", "Composite"]
        positions, widths = self._horizontal_layout([23, 23, 23, 23, 23, 23], left_mm=5, right_mm=5)
        for i, (label, x, w) in enumerate(zip(steps, positions, widths)):
            self._box(c, x, 29 * mm, w, 13 * mm, label, fill=PALE_TEAL if i < 3 else PALE_BLUE, stroke=TEAL if i < 3 else BLUE, size=5.9)
            if i < len(steps) - 1:
                self._arrow(c, x + w, 35.5 * mm, positions[i + 1], 35.5 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.3)
        c.drawCentredString(self.width / 2, 18 * mm, "Scripts and user actions can change the DOM and trigger later rendering work again.")

    def _draw_debugging_loop(self, c):
        labels = ["1  Observe", "2  Hypothesize", "3  Test", "4  Change one factor", "5  Record"]
        positions = [(10, 33), (54, 43), (105, 43), (124, 25), (73, 13)]
        widths = [28, 32, 25, 38, 27]
        for label, (x, y), w in zip(labels, positions, widths): self._box(c, x * mm, y * mm, w * mm, 10 * mm, label, size=6.3)
        points = [(38,38,54,48),(86,48,105,48),(130,48,143,35),(124,30,100,18),(73,18,24,33)]
        for x1,y1,x2,y2 in points: self._arrow(c,x1*mm,y1*mm,x2*mm,y2*mm)

    def _draw_html_tree(self, c):
        nodes = [("html", 76, 43, 25), ("head", 42, 30, 25), ("body", 110, 30, 25), ("title", 23, 17, 25), ("meta", 58, 17, 25), ("header", 92, 17, 25), ("main", 126, 17, 25)]
        centers = {}
        for label, x, y, w in nodes:
            self._box(c, x*mm, y*mm, w*mm, 9*mm, label, size=6.4); centers[label]=((x+w/2)*mm,y*mm)
        for parent, child in [("html","head"),("html","body"),("head","title"),("head","meta"),("body","header"),("body","main")]:
            px,py=centers[parent]; cx,cy=centers[child]; c.setStrokeColor(RULE); c.line(px,py,cx,cy+9*mm)

    def _draw_git_workflow(self, c):
        labels = [("Working tree", PALE_BLUE, BLUE), ("Staging area", PALE_TEAL, TEAL), ("Local repository", PALE_BLUE, BLUE), ("Remote repository", PALE_GOLD, HexColor("#B06A2F"))]
        positions, widths = self._horizontal_layout([32, 32, 38, 35], left_mm=6, right_mm=6)
        for (label, fill, stroke), x, width in zip(labels, positions, widths):
            self._box(c, x, 29 * mm, width, 14 * mm, label, fill=fill, stroke=stroke, size=6.3)
        for i in range(3):
            self._arrow(c, positions[i] + widths[i], 36 * mm, positions[i + 1], 36 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans",6.2)
        for i, command in enumerate(["git add", "git commit", "git push"]):
            midpoint = (positions[i] + widths[i] + positions[i + 1]) / 2
            c.drawCentredString(midpoint, 20 * mm, command)

    def _draw_html_anatomy(self, c):
        segments = [
            ("<a", "tag name", 13, NAVY),
            ('class="event-link"', "attribute", 39, BLUE),
            ('href="/events"', "attribute", 36, TEAL),
            (">", "boundary", 7, HexColor("#6B5CA5")),
            ("Robotics event", "text content", 37, HexColor("#B06A2F")),
            ("</a>", "closing tag", 18, NAVY),
        ]
        positions, widths = self._horizontal_layout(
            [item[2] for item in segments], left_mm=5, right_mm=5
        )
        for (value, label, _width_mm, color), x, width in zip(segments, positions, widths):
            c.setFillColor(color)
            c.roundRect(x, 38 * mm, width, 10 * mm, 1.2 * mm, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont("BookMono-Bold", 5.5 if width < 20 * mm else 5.9)
            c.drawCentredString(x + width / 2, 41.7 * mm, value)
            c.setFillColor(INK)
            c.setFont("BookSans-Bold", 5.5)
            c.drawCentredString(x + width / 2, 32 * mm, label)
        self._arrow(c, self.width / 2, 29 * mm, self.width / 2, 23 * mm)
        self._box(
            c,
            38 * mm,
            12 * mm,
            self.width - 76 * mm,
            10 * mm,
            "DOM anchor node: class + href + text",
            fill=PALE_TEAL,
            stroke=TEAL,
            size=6.4,
        )

    def _draw_html_edit_preview_workflow(self, c):
        labels = ["VS Code editor", "Saved HTML file", "Node.js server", "Browser page"]
        details = [
            "type markup",
            "week-02/index.html",
            "localhost:8000",
            "rendered output",
        ]
        fills = [PALE_BLUE, PALE_TEAL, PALE_GOLD, WHITE]
        strokes = [BLUE, TEAL, HexColor("#B06A2F"), NAVY]
        positions, widths = self._horizontal_layout([31, 38, 33, 35], left_mm=6, right_mm=6)
        for index, (label, detail, fill, stroke, x, width) in enumerate(
            zip(labels, details, fills, strokes, positions, widths)
        ):
            self._box(c, x, 34 * mm, width, 13 * mm, label, fill=fill, stroke=stroke, size=5.9)
            c.setFillColor(INK)
            c.setFont("BookMono" if index in {1, 2} else "BookSans", 5.2)
            c.drawCentredString(x + width / 2, 28 * mm, detail)
            if index < len(labels) - 1:
                self._arrow(c, x + width, 40.5 * mm, positions[index + 1], 40.5 * mm, color=stroke)

        arrow_labels = ["Ctrl+S / save", "HTTP server reads", "GET / and render"]
        c.setFillColor(MUTED)
        c.setFont("BookSans", 5.0)
        for index, label in enumerate(arrow_labels):
            midpoint = (positions[index] + widths[index] + positions[index + 1]) / 2
            c.drawCentredString(midpoint, 49.5 * mm, label)

        c.setFillColor(PALE_TEAL)
        c.setStrokeColor(TEAL)
        c.roundRect(25 * mm, 13 * mm, self.width - 50 * mm, 8 * mm, 1.4 * mm, fill=1, stroke=1)
        c.setFillColor(INK)
        c.setFont("BookSans-Bold", 5.8)
        c.drawCentredString(
            self.width / 2,
            16 * mm,
            "After another edit: save in VS Code, then reload the browser to request the new file.",
        )

    def _draw_semantic_landmarks(self, c):
        x, y, w, h = 23 * mm, 13 * mm, self.width - 46 * mm, 37 * mm
        c.setFillColor(WHITE); c.setStrokeColor(NAVY); c.setLineWidth(1)
        c.roundRect(x, y, w, h, 2.5 * mm, fill=1, stroke=1)
        self._box(c, x + 4 * mm, y + 27 * mm, w - 8 * mm, 6 * mm, "header", fill=PALE_BLUE, size=6.2)
        self._box(c, x + 4 * mm, y + 19 * mm, 28 * mm, 6 * mm, "nav", fill=PALE_TEAL, stroke=TEAL, size=6.2)
        self._box(c, x + 35 * mm, y + 9 * mm, w - 39 * mm, 16 * mm, "main", fill=PALE_BLUE, size=6.4)
        self._box(c, x + 39 * mm, y + 12 * mm, 42 * mm, 7 * mm, "section", fill=WHITE, stroke=TEAL, size=6.0)
        self._box(c, x + 84 * mm, y + 12 * mm, w - 88 * mm, 7 * mm, "article", fill=WHITE, stroke=TEAL, size=6.0)
        self._box(c, x + 4 * mm, y + 2 * mm, w - 8 * mm, 5 * mm, "footer", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.9)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.2)
        c.drawCentredString(self.width / 2, 52 * mm, "One document, several regions with distinct purposes")

    def _draw_form_data_flow(self, c):
        labels = [("Visible label", PALE_TEAL, TEAL), ("Named control", PALE_BLUE, BLUE), ("name=value", PALE_GOLD, HexColor("#B06A2F")), ("Server validation", PALE_BLUE, NAVY)]
        positions, widths = self._horizontal_layout([31, 33, 31, 39], left_mm=7, right_mm=7)
        for (label, fill, stroke), x, width in zip(labels, positions, widths):
            self._box(c, x, 29 * mm, width, 13 * mm, label, fill=fill, stroke=stroke, size=6.3)
        for index in range(3):
            self._arrow(c, positions[index] + widths[index], 35.5 * mm, positions[index + 1], 35.5 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.1)
        notes = ["for -> id", "form rules", "HTTP request"]
        for index, note in enumerate(notes):
            midpoint = (positions[index] + widths[index] + positions[index + 1]) / 2
            c.drawCentredString(midpoint, 22 * mm, note)
        c.drawCentredString(self.width / 2, 15 * mm, "Client constraints improve feedback; the server still treats every value as untrusted.")

    def _draw_accessibility_tree(self, c):
        labels = [("HTML source", PALE_BLUE, BLUE), ("DOM + state", PALE_TEAL, TEAL), ("Accessibility tree", PALE_GOLD, HexColor("#B06A2F")), ("Assistive technology", PALE_BLUE, NAVY)]
        positions, widths = self._horizontal_layout([29, 31, 39, 42], left_mm=5, right_mm=5)
        for (label, fill, stroke), x, width in zip(labels, positions, widths):
            self._box(c, x, 29 * mm, width, 14 * mm, label, fill=fill, stroke=stroke, size=6.1)
        for index in range(3):
            self._arrow(c, positions[index] + widths[index], 36 * mm, positions[index + 1], 36 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.1)
        c.drawCentredString(self.width / 2, 20 * mm, "Roles, names, states, values, and relationships are exposed through platform APIs.")
        c.drawCentredString(self.width / 2, 15 * mm, "CSS and JavaScript can alter what is present, visible, operable, or exposed.")

    def _draw_css_rule_anatomy(self, c):
        c.setFillColor(INK); c.setFont("BookMono", 9)
        c.drawCentredString(self.width / 2, 49 * mm, ".event-card { padding: 1rem; }")
        labels = ["Selector", "Declaration block", "Property", "Value"]
        examples = [".event-card", "{ ... }", "padding", "1rem"]
        fills = [PALE_BLUE, PALE_TEAL, PALE_GOLD, WHITE]
        strokes = [BLUE, TEAL, HexColor("#B06A2F"), NAVY]
        positions, widths = self._horizontal_layout([31, 39, 29, 25], left_mm=8, right_mm=8)
        for index, (label, example, fill, stroke, x, width) in enumerate(zip(labels, examples, fills, strokes, positions, widths)):
            self._box(c, x, 27 * mm, width, 13 * mm, label, fill=fill, stroke=stroke, size=6.1)
            c.setFillColor(INK); c.setFont("BookMono", 6.4)
            c.drawCentredString(x + width / 2, 21.5 * mm, example)
            if index < len(labels) - 1:
                self._arrow(c, x + width, 33.5 * mm, positions[index + 1], 33.5 * mm, color=stroke)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.1)
        c.drawCentredString(self.width / 2, 13.5 * mm, "The selector finds candidates; each property-value declaration proposes presentation.")

    def _draw_selector_matching(self, c):
        left_x = 8 * mm
        self._box(c, left_x, 38 * mm, 56 * mm, 12 * mm, 'article class="event-card"', fill=PALE_BLUE, stroke=BLUE, size=5.7)
        self._box(c, left_x + 9 * mm, 22 * mm, 38 * mm, 10 * mm, "h3", fill=WHITE, stroke=NAVY, size=6.1)
        self._arrow(c, left_x + 28 * mm, 38 * mm, left_x + 28 * mm, 32 * mm, color=BLUE)
        rows = [
            (".event-card", "matches article", PALE_TEAL, TEAL),
            (".event-card h3", "matches h3", PALE_TEAL, TEAL),
            (".event-card .featured", "no match", PALE_GOLD, HexColor("#B06A2F")),
        ]
        right_x = 79 * mm
        for index, (selector, result, fill, stroke) in enumerate(rows):
            y = (42 - index * 13) * mm
            self._box(c, right_x, y, 50 * mm, 9 * mm, selector, fill=fill, stroke=stroke, size=5.6)
            self._box(c, right_x + 55 * mm, y, 31 * mm, 9 * mm, result, fill=WHITE, stroke=stroke, size=5.5)
            self._arrow(c, right_x + 50 * mm, y + 4.5 * mm, right_x + 55 * mm, y + 4.5 * mm, color=stroke)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 13 * mm, "A space means descendant relationship; no space can combine conditions on one element.")

    def _draw_css_cascade(self, c):
        labels = ["Relevant", "Origin +", "Layer", "Specificity", "Scope", "Order", "Winner"]
        colors_list = [NAVY, BLUE, TEAL, HexColor("#6B5CA5"), HexColor("#8A6F40"), HexColor("#B06A2F"), HexColor("#167A55")]
        positions, widths = self._horizontal_layout([20, 22, 19, 25, 19, 19, 21], left_mm=4, right_mm=4)
        for index, (label, color, x, width) in enumerate(zip(labels, colors_list, positions, widths)):
            self._box(c, x, 30 * mm, width, 12 * mm, label, fill=WHITE if index < 5 else PALE_TEAL, stroke=color, size=6.0)
            if index < len(labels) - 1:
                self._arrow(c, x + width, 36 * mm, positions[index + 1], 36 * mm, color=color)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.1)
        c.drawCentredString(self.width / 2, 20 * mm, "Origin includes importance; scope proximity applies only after specificity ties.")
        c.drawCentredString(self.width / 2, 15 * mm, "Order of appearance decides only after every earlier dimension no longer distinguishes candidates.")

    def _draw_box_model(self, c):
        cx, cy = self.width / 2, 34 * mm
        layers = [
            (128 * mm, 34 * mm, PALE_GOLD, HexColor("#B06A2F"), "margin"),
            (104 * mm, 28 * mm, PALE_BLUE, BLUE, "border"),
            (80 * mm, 22 * mm, PALE_TEAL, TEAL, "padding"),
            (50 * mm, 14 * mm, WHITE, NAVY, "content"),
        ]
        for width, height, fill, stroke, label in layers:
            c.setFillColor(fill); c.setStrokeColor(stroke); c.setLineWidth(0.8)
            c.rect(cx - width / 2, cy - height / 2, width, height, fill=1, stroke=1)
            c.setFillColor(INK); c.setFont("BookSans-Bold", 5.9)
            c.drawString(cx - width / 2 + 2 * mm, cy + height / 2 - 3 * mm, label)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.1)
        c.drawCentredString(self.width / 2, 13 * mm, "border-box includes content, padding, and border; margin remains outside.")

    def _draw_logical_axes(self, c):
        panels = [
            (8 * mm, "Horizontal LTR", "inline start", "inline end", False),
            (92 * mm, "Horizontal RTL", "inline start", "inline end", True),
        ]
        for x, title, start_label, end_label, reverse in panels:
            w = 69 * mm
            c.setFillColor(WHITE); c.setStrokeColor(RULE); c.roundRect(x, 18 * mm, w, 34 * mm, 2 * mm, fill=1, stroke=1)
            c.setFillColor(INK); c.setFont("BookSans-Bold", 6.5); c.drawCentredString(x + w / 2, 46 * mm, title)
            mid_y = 34 * mm
            if reverse:
                self._arrow(c, x + w - 9 * mm, mid_y, x + 9 * mm, mid_y, color=TEAL)
                c.setFont("BookSans", 5.5); c.drawString(x + w - 26 * mm, 37.5 * mm, start_label); c.drawString(x + 5 * mm, 27 * mm, end_label)
            else:
                self._arrow(c, x + 9 * mm, mid_y, x + w - 9 * mm, mid_y, color=TEAL)
                c.setFont("BookSans", 5.5); c.drawString(x + 5 * mm, 37.5 * mm, start_label); c.drawRightString(x + w - 5 * mm, 27 * mm, end_label)
            self._arrow(c, x + w / 2, 42 * mm, x + w / 2, 22 * mm, color=BLUE)
            c.setFillColor(MUTED); c.setFont("BookSans", 5.5); c.drawCentredString(x + w / 2 + 13 * mm, 23 * mm, "block flow")
        c.setFillColor(MUTED); c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 12.5 * mm, "padding-inline and margin-inline adapt when the document direction changes.")

    def _draw_rem_em_scale(self, c):
        left_x, panel_y = 5 * mm, 14 * mm
        panel_w, panel_h = 79 * mm, 50 * mm
        right_x = self.width - 5 * mm - panel_w

        for x in (left_x, right_x):
            c.setFillColor(WHITE)
            c.setStrokeColor(RULE)
            c.setLineWidth(0.8)
            c.roundRect(x, panel_y, panel_w, panel_h, 2 * mm, fill=1, stroke=1)

        c.setFillColor(INK)
        c.setFont("BookSans-Bold", 6.8)
        c.drawCentredString(left_x + panel_w / 2, 59 * mm, "rem: one document-wide reference")
        c.drawCentredString(right_x + panel_w / 2, 59 * mm, "em: a component-local chain")

        self._box(c, left_x + 10 * mm, 45 * mm, 59 * mm, 9 * mm, "html computed font-size = 16px", fill=PALE_BLUE, stroke=BLUE, size=5.9)
        child_width = 20 * mm
        child_x = [left_x + 5 * mm, left_x + 29.5 * mm, left_x + 54 * mm]
        child_labels = ["0.5rem = 8px", "1rem = 16px", "2rem = 32px"]
        for x, label in zip(child_x, child_labels):
            self._box(c, x, 27 * mm, child_width, 9 * mm, label, fill=PALE_TEAL, stroke=TEAL, size=5.2)
            self._arrow(c, left_x + panel_w / 2, 45 * mm, x + child_width / 2, 36 * mm, color=BLUE)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 5.4)
        c.drawCentredString(left_x + panel_w / 2, 19 * mm, "Root 20px -> 10px, 20px, and 40px")

        self._box(c, right_x + 7 * mm, 45 * mm, 65 * mm, 9 * mm, "Parent font-size = 16px", fill=PALE_BLUE, stroke=BLUE, size=5.9)
        self._box(c, right_x + 7 * mm, 32 * mm, 65 * mm, 9 * mm, "Card font-size: 1.25em -> 20px", fill=PALE_TEAL, stroke=TEAL, size=5.6)
        self._arrow(c, right_x + panel_w / 2, 45 * mm, right_x + panel_w / 2, 41 * mm, color=BLUE)
        self._box(c, right_x + 4 * mm, 19 * mm, 34 * mm, 9 * mm, "padding: 1em -> 20px", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.0)
        self._box(c, right_x + 41 * mm, 19 * mm, 34 * mm, 9 * mm, "tag: 0.8em -> 16px", fill=WHITE, stroke=NAVY, size=5.0)
        self._arrow(c, right_x + panel_w / 2, 32 * mm, right_x + 21 * mm, 28 * mm, color=TEAL)
        self._arrow(c, right_x + panel_w / 2, 32 * mm, right_x + 58 * mm, 28 * mm, color=TEAL)

        c.setFillColor(MUTED)
        c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 8 * mm, "The arrows identify the font size used as the reference for each calculation.")

    def _draw_layout_systems(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 7)
        c.drawString(12 * mm, 46 * mm, "Flexbox")
        c.drawString(96 * mm, 46 * mm, "Grid")
        for index, width in enumerate([22, 29, 18]):
            self._box(c, (12 + sum([22, 29, 18][:index]) + index * 3) * mm, 28 * mm, width * mm, 11 * mm, f"Item {index + 1}", fill=PALE_TEAL, stroke=TEAL, size=5.8)
        for row in range(2):
            for col in range(3):
                self._box(c, (96 + col * 21) * mm, (33 - row * 12) * mm, 18 * mm, 9 * mm, f"{row + 1},{col + 1}", fill=PALE_BLUE, stroke=BLUE, size=5.7)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.1)
        c.drawString(12 * mm, 19 * mm, "one primary axis")
        c.drawString(96 * mm, 17 * mm, "coordinated rows and columns")

    def _draw_responsive_reflow(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.5)
        c.drawString(9 * mm, 47 * mm, "Narrow container")
        c.drawString(76 * mm, 47 * mm, "Wide container")
        c.setStrokeColor(RULE); c.setFillColor(WHITE)
        c.roundRect(9 * mm, 14 * mm, 48 * mm, 30 * mm, 2 * mm, fill=1, stroke=1)
        for row in range(3):
            self._box(c, 14 * mm, (34 - row * 8) * mm, 38 * mm, 6 * mm, f"Card {row + 1}", fill=PALE_TEAL, stroke=TEAL, size=5.5)
        c.roundRect(76 * mm, 14 * mm, self.width - 85 * mm, 30 * mm, 2 * mm, fill=1, stroke=1)
        wide_width = (self.width - 97 * mm) / 3
        for col in range(3):
            self._box(c, 81 * mm + col * (wide_width + 3 * mm), 22 * mm, wide_width, 14 * mm, f"Card {col + 1}", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        self._arrow(c, 60 * mm, 29 * mm, 72 * mm, 29 * mm)

    def _draw_container_query(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.7)
        c.drawString(8 * mm, 52 * mm, "One viewport: 1200px")
        c.setFillColor(WHITE); c.setStrokeColor(RULE); c.roundRect(8 * mm, 16 * mm, self.width - 16 * mm, 32 * mm, 2 * mm, fill=1, stroke=1)
        main_x, main_w = 14 * mm, 91 * mm
        side_x, side_w = 112 * mm, self.width - 126 * mm
        self._box(c, main_x, 35 * mm, main_w, 9 * mm, "Main container: 25rem", fill=PALE_BLUE, stroke=BLUE, size=6.0)
        self._box(c, side_x, 35 * mm, side_w, 9 * mm, "Sidebar: 15rem", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.8)
        self._box(c, main_x + 5 * mm, 21 * mm, 50 * mm, 10 * mm, "Event card content", fill=PALE_TEAL, stroke=TEAL, size=5.8)
        self._box(c, main_x + 60 * mm, 21 * mm, 25 * mm, 10 * mm, "Action", fill=WHITE, stroke=TEAL, size=5.8)
        self._box(c, side_x + 5 * mm, 25 * mm, side_w - 10 * mm, 7 * mm, "Content", fill=PALE_TEAL, stroke=TEAL, size=5.5)
        self._box(c, side_x + 5 * mm, 18 * mm, side_w - 10 * mm, 5 * mm, "Action below", fill=WHITE, stroke=HexColor("#B06A2F"), size=5.0)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 11.5 * mm, "The same component crosses its 20rem threshold only in the wider container.")

    def _draw_css_devtools_evidence(self, c):
        labels = ["Network", "Matched rule", "Cascade winner", "Computed box", "Layout overlay"]
        notes = ["CSS loaded", "selector applies", "not crossed out", "used values", "tracks + overflow"]
        colors_list = [NAVY, BLUE, TEAL, HexColor("#6B5CA5"), HexColor("#B06A2F")]
        positions, widths = self._horizontal_layout([25, 30, 31, 29, 31], left_mm=5, right_mm=5)
        for index, (label, note, stroke, x, width) in enumerate(zip(labels, notes, colors_list, positions, widths)):
            self._box(c, x, 31 * mm, width, 12 * mm, label, fill=WHITE if index < 4 else PALE_GOLD, stroke=stroke, size=5.7)
            c.setFillColor(MUTED); c.setFont("BookSans", 5.1); c.drawCentredString(x + width / 2, 25 * mm, note)
            if index < len(labels) - 1:
                self._arrow(c, x + width, 37 * mm, positions[index + 1], 37 * mm, color=stroke)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 14.5 * mm, "Stop at the first failed link in the evidence chain; do not compensate downstream.")

    def _draw_javascript_host_boundary(self, c):
        self._box(c, 59 * mm, 31 * mm, 52 * mm, 18 * mm, "ECMAScript language", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=7.0)
        self._box(c, 8 * mm, 19 * mm, 42 * mm, 16 * mm, "Browser host", fill=PALE_BLUE, stroke=BLUE, size=6.8)
        self._box(c, 120 * mm, 19 * mm, 42 * mm, 16 * mm, "Node.js host", fill=PALE_TEAL, stroke=TEAL, size=6.8)
        self._arrow(c, 59 * mm, 37 * mm, 50 * mm, 29 * mm, color=BLUE)
        self._arrow(c, 111 * mm, 37 * mm, 120 * mm, 29 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.8)
        c.drawCentredString(29 * mm, 13 * mm, self._t("document, events, storage"))
        c.drawCentredString(141 * mm, 13 * mm, self._t("process, files, server APIs"))
        c.drawCentredString(self.width / 2, 57 * mm, self._t("values - operators - control flow - functions - arrays - objects"))

    def _draw_javascript_evaluation(self, c):
        labels = ["capacity", "-", "registered", "18", "remaining"]
        widths_mm = [31, 14, 34, 20, 31]
        positions, widths = self._horizontal_layout(widths_mm, left_mm=8, right_mm=8)
        for i, (label, x, w) in enumerate(zip(labels, positions, widths)):
            fill = PALE_BLUE if i in (0, 2) else PALE_GOLD if i == 3 else PALE_TEAL
            self._box(c, x, 31 * mm, w, 12 * mm, label, fill=fill, stroke=BLUE if i < 3 else TEAL, size=6.2)
            if i < len(labels) - 1: self._arrow(c, x + w, 37 * mm, positions[i + 1], 37 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 21 * mm, self._t("Evaluate the expression -> produce 18 -> bind the name remaining"))

    def _draw_javascript_control_flow(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.3)
        c.drawString(7 * mm, 81 * mm, self._t("BRANCH: test in order; run one path"))
        self._box(c, 8 * mm, 63 * mm, 38 * mm, 11 * mm, "remaining === 0?", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        self._box(c, 105 * mm, 69 * mm, 53 * mm, 10 * mm, '"full"', fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.8)
        self._box(c, 105 * mm, 57 * mm, 53 * mm, 10 * mm, "test next condition", fill=PALE_TEAL, stroke=TEAL, size=5.5)
        self._arrow(c, 46 * mm, 70 * mm, 105 * mm, 74 * mm, color=HexColor("#B06A2F"))
        self._arrow(c, 46 * mm, 67 * mm, 105 * mm, 62 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.5)
        c.drawCentredString(75 * mm, 75 * mm, self._t("true branch"))
        c.drawCentredString(75 * mm, 60.5 * mm, self._t("false branch"))

        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.3)
        c.drawString(7 * mm, 52 * mm, self._t("LOOP: choose from the controlling information"))
        self._box(c, 7 * mm, 36 * mm, 36 * mm, 10 * mm, "each value?", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        self._box(c, 48 * mm, 36 * mm, 36 * mm, 10 * mm, "need index?", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        self._box(c, 89 * mm, 36 * mm, 36 * mm, 10 * mm, "test first?", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        self._box(c, 130 * mm, 36 * mm, 32 * mm, 10 * mm, "run once?", fill=PALE_BLUE, stroke=BLUE, size=5.5)
        results = [("for...of", 7), ("for", 48), ("while", 89), ("do...while", 130)]
        for label, x in results:
            width = 36 if x < 130 else 32
            self._box(c, x * mm, 19 * mm, width * mm, 9 * mm, label, fill=PALE_TEAL, stroke=TEAL, size=5.5)
            self._arrow(c, (x + width / 2) * mm, 36 * mm, (x + width / 2) * mm, 28 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.2)
        c.drawCentredString(self.width / 2, 12 * mm, self._t("Every loop still needs progress toward an exit; for...in is for enumerable object keys."))

    def _draw_function_call_boundary(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.5)
        c.drawString(7 * mm, 72 * mm, self._t("ONE CALL FRAME"))
        self._box(c, 7 * mm, 48 * mm, 42 * mm, 16 * mm, "argument: events[0]", fill=PALE_BLUE, stroke=BLUE, size=5.7)
        self._box(c, 62 * mm, 43 * mm, 50 * mm, 26 * mm, "parameter event + body", fill=PALE_TEAL, stroke=TEAL, size=5.9)
        self._box(c, 126 * mm, 56 * mm, 35 * mm, 12 * mm, "return: 18", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.7)
        self._box(c, 126 * mm, 40 * mm, 35 * mm, 12 * mm, "or throw Error", fill=WHITE, stroke=HexColor("#B85C4A"), size=5.5)
        self._arrow(c, 49 * mm, 56 * mm, 62 * mm, 56 * mm, color=BLUE)
        self._arrow(c, 112 * mm, 58 * mm, 126 * mm, 62 * mm, color=TEAL)
        self._arrow(c, 112 * mm, 52 * mm, 126 * mm, 46 * mm, color=HexColor("#B85C4A"))
        c.setFillColor(MUTED); c.setFont("BookSans", 4.9)
        c.drawCentredString(55.5 * mm, 61 * mm, self._t("bind input"))

        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.1)
        c.drawString(7 * mm, 31 * mm, self._t("CALL-SITE FORMS"))
        labels = ["direct fn(x)", "method obj.fn(x)", "callback map(fn)", "construct new C(x)"]
        positions, widths = self._horizontal_layout([31, 34, 36, 37], left_mm=7, right_mm=7)
        for label, x, width in zip(labels, positions, widths):
            self._box(c, x, 16 * mm, width, 10 * mm, label, fill=WHITE, stroke=NAVY, size=5.1)

    def _draw_javascript_array_indexes(self, c):
        values = [("technology", 0), ("arts", 1), ("community", 2)]
        cell_w = 47 * mm
        gap = 5 * mm
        start_x = (self.width - (3 * cell_w + 2 * gap)) / 2
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.8)
        c.drawCentredString(self.width / 2, 65 * mm, "categories.length = 3")
        for position, (value, index) in enumerate(values):
            x = start_x + position * (cell_w + gap)
            c.setFillColor(MUTED); c.setFont("BookSans-Bold", 5.7)
            c.drawCentredString(x + cell_w / 2, 55 * mm, f"{self._t('index')} {index}")
            self._box(c, x, 36 * mm, cell_w, 14 * mm, f'"{value}"', fill=PALE_BLUE if index != 1 else PALE_TEAL, stroke=BLUE if index != 1 else TEAL, size=5.8)
            c.setFillColor(MUTED); c.setFont("BookMono", 5.0)
            c.drawCentredString(x + cell_w / 2, 29 * mm, f"categories[{index}]")
        self._arrow(c, start_x + cell_w / 2, 23 * mm, start_x + cell_w / 2, 35 * mm, color=BLUE)
        self._arrow(c, start_x + 2 * (cell_w + gap) + cell_w / 2, 23 * mm, start_x + 2 * (cell_w + gap) + cell_w / 2, 35 * mm, color=TEAL)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.6)
        c.drawCentredString(start_x + cell_w / 2, 18 * mm, self._t("first index = 0"))
        c.drawCentredString(start_x + 2 * (cell_w + gap) + cell_w / 2, 18 * mm, self._t("last index = length - 1 = 2"))

    def _draw_javascript_array_pipeline(self, c):
        xs, widths = self._horizontal_layout([48, 42, 46], left_mm=7, right_mm=7)
        panels = [
            ("SOURCE ARRAY", "3 event objects", PALE_BLUE, BLUE),
            ("filter(featured)", "2 event objects", PALE_GOLD, HexColor("#B06A2F")),
            ("map(title)", "2 strings", PALE_TEAL, TEAL),
        ]
        for index, ((title, detail, fill, stroke), x, width) in enumerate(zip(panels, xs, widths)):
            self._box(c, x, 38 * mm, width, 18 * mm, title, fill=fill, stroke=stroke, size=5.9)
            c.setFillColor(MUTED); c.setFont("BookSans", 5.2)
            c.drawCentredString(x + width / 2, 31 * mm, self._t(detail))
            if index < 2:
                self._arrow(c, x + width, 47 * mm, xs[index + 1], 47 * mm, color=stroke)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.1)
        c.drawCentredString(self.width / 2, 65 * mm, self._t("Value shape changes at each named stage"))
        c.setFillColor(MUTED); c.setFont("BookSans", 5.7)
        c.drawCentredString(self.width / 2, 20 * mm, self._t("filter may change count; map preserves count and changes each selected value"))
        c.drawCentredString(self.width / 2, 14 * mm, self._t("Both operations return new arrays; neither deeply copies the event objects."))

    def _draw_value_reference_identity(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.6)
        c.drawString(8 * mm, 61 * mm, self._t("Primitive assignment"))
        c.drawString(91 * mm, 61 * mm, self._t("Object assignment"))
        self._box(c, 8 * mm, 40 * mm, 27 * mm, 11 * mm, "first = 62", fill=PALE_BLUE, stroke=BLUE, size=5.8)
        self._box(c, 47 * mm, 40 * mm, 27 * mm, 11 * mm, "second = 62", fill=PALE_BLUE, stroke=BLUE, size=5.8)
        self._arrow(c, 35 * mm, 45.5 * mm, 47 * mm, 45.5 * mm, color=BLUE)
        self._box(c, 91 * mm, 44 * mm, 27 * mm, 10 * mm, "first", fill=PALE_TEAL, stroke=TEAL, size=6.0)
        self._box(c, 91 * mm, 24 * mm, 27 * mm, 10 * mm, "second", fill=PALE_TEAL, stroke=TEAL, size=6.0)
        self._box(c, 135 * mm, 31 * mm, 28 * mm, 16 * mm, "one event object", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.6)
        self._arrow(c, 118 * mm, 49 * mm, 135 * mm, 42 * mm, color=TEAL)
        self._arrow(c, 118 * mm, 29 * mm, 135 * mm, 36 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.8)
        c.drawString(8 * mm, 25 * mm, self._t("Later reassignment does not change the other number."))
        c.drawString(91 * mm, 16 * mm, self._t("Mutation through either binding is visible through both."))

    def _draw_javascript_debugging(self, c):
        labels = ["Observe", "Read error", "Locate frame", "Inspect values", "Repair", "Retest"]
        widths_mm = [23, 27, 29, 29, 22, 22]
        positions, widths = self._horizontal_layout(widths_mm, left_mm=4, right_mm=4)
        for i, (label, x, w) in enumerate(zip(labels, positions, widths)):
            self._box(c, x, 32 * mm, w, 12 * mm, label, fill=PALE_TEAL if i in (0, 5) else WHITE, stroke=TEAL if i in (0, 5) else BLUE, size=5.5)
            if i < len(labels) - 1: self._arrow(c, x + w, 38 * mm, positions[i + 1], 38 * mm, color=BLUE)
        c.setFillColor(MUTED); c.setFont("BookSans", 6.0)
        c.drawCentredString(self.width / 2, 22 * mm, self._t("Stop at the first violated contract; a later symptom may be only a consequence."))

    def _draw_javascript_call_stack_closure(self, c):
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.8)
        c.drawString(8 * mm, 65 * mm, self._t("ACTIVE CALL STACK"))
        c.drawString(103 * mm, 65 * mm, self._t("RETURNED CLOSURE"))

        stack_x = 12 * mm
        frames = [
            ("seatsRemaining(event)", 42 * mm, PALE_GOLD, HexColor("#B06A2F")),
            ("summarizeEvents(events)", 29 * mm, PALE_TEAL, TEAL),
            ("module body", 16 * mm, PALE_BLUE, BLUE),
        ]
        for label, y, fill, stroke in frames:
            self._box(c, stack_x, y, 66 * mm, 10 * mm, label, fill=fill, stroke=stroke, size=5.8)
        self._arrow(c, 45 * mm, 26 * mm, 45 * mm, 29 * mm, color=TEAL)
        self._arrow(c, 45 * mm, 39 * mm, 45 * mm, 42 * mm, color=HexColor("#B06A2F"))
        c.setFillColor(MUTED); c.setFont("BookSans", 5.2)
        c.drawCentredString(45 * mm, 11 * mm, self._t("return removes the top frame"))

        self._box(c, 108 * mm, 43 * mm, 41 * mm, 12 * mm, "returned function", fill=PALE_BLUE, stroke=BLUE, size=5.8)
        self._box(c, 108 * mm, 20 * mm, 41 * mm, 12 * mm, "count binding", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.0)
        self._arrow(c, 128 * mm, 43 * mm, 128 * mm, 32 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.2)
        c.drawCentredString(128 * mm, 13 * mm, self._t("later calls still reach count"))

    def _draw_javascript_prototype_chain(self, c):
        labels = [
            ("event object", "own: title, capacity", PALE_BLUE, BLUE),
            ("eventMethods", "inherited: describe()", PALE_TEAL, TEAL),
            ("Object.prototype", "shared base methods", PALE_GOLD, HexColor("#B06A2F")),
            ("null", "lookup ends", WHITE, NAVY),
        ]
        positions, widths = self._horizontal_layout([35, 39, 43, 24], left_mm=6, right_mm=6)
        for index, ((title, detail, fill, stroke), x, width) in enumerate(zip(labels, positions, widths)):
            self._box(c, x, 35 * mm, width, 15 * mm, title, fill=fill, stroke=stroke, size=5.7)
            c.setFillColor(MUTED); c.setFont("BookSans", 4.7)
            c.drawCentredString(x + width / 2, 29 * mm, self._t(detail))
            if index < len(labels) - 1:
                self._arrow(c, x + width, 42.5 * mm, positions[index + 1], 42.5 * mm, color=stroke)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.5)
        c.drawCentredString(self.width / 2, 59 * mm, self._t("Lookup for event.describe"))
        c.setFillColor(MUTED); c.setFont("BookSans", 5.7)
        c.drawCentredString(self.width / 2, 16 * mm, self._t("Stop at the first matching property; an own property can shadow an inherited one."))

    def _draw_javascript_module_graph(self, c):
        self._box(c, 10 * mm, 40 * mm, 47 * mm, 15 * mm, "index.js", fill=PALE_BLUE, stroke=BLUE, size=6.4)
        self._box(c, 10 * mm, 18 * mm, 47 * mm, 15 * mm, "events.test.js", fill=PALE_TEAL, stroke=TEAL, size=6.2)
        self._box(c, 104 * mm, 29 * mm, 55 * mm, 18 * mm, "events.js", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.6)
        self._arrow(c, 57 * mm, 47 * mm, 104 * mm, 40 * mm, color=BLUE)
        self._arrow(c, 57 * mm, 25 * mm, 104 * mm, 34 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.3)
        c.drawCentredString(80 * mm, 49 * mm, self._t("imports"))
        c.drawCentredString(80 * mm, 23 * mm, self._t("imports"))
        c.setFillColor(INK); c.setFont("BookSans-Bold", 6.0)
        c.drawCentredString(131.5 * mm, 22 * mm, self._t("domain logic has no interface import"))

    def _draw_javascript_loop_trace(self, c):
        turkish = self.language == "tr"
        headings = ("Dizin", "i < 3", "Okunan", "Önceki → yeni toplam") if turkish else (
            "Index", "i < 3", "Read", "Prior → new total"
        )
        step = "doğru" if turkish else "true"
        exit_step = "yanlış" if turkish else "false"
        rows = [
            ("i = 0", step, "seats[0] = 2", "0 → 2"),
            ("i = 1", step, "seats[1] = 0", "2 → 2"),
            ("i = 2", step, "seats[2] = 5", "2 → 7"),
            ("i = 3", exit_step, "okuma yok" if turkish else "no read", "7"),
        ]
        xs, ws = self._horizontal_layout([24, 28, 37, 51], left_mm=8, right_mm=8)
        c.setFillColor(NAVY)
        c.setFont("BookSans-Bold", 8)
        c.drawCentredString(self.width / 2, 81 * mm, "seats = [2, 0, 5]")
        for heading, x, width in zip(headings, xs, ws):
            c.drawCentredString(x + width / 2, 71 * mm, heading)
        for position, row in enumerate(rows):
            y = (57 - position * 14) * mm
            for column, (entry, x, width) in enumerate(zip(row, xs, ws)):
                palette = PALE_GOLD if position == 3 else PALE_TEAL if column == 3 else PALE_BLUE
                ink = HexColor("#B06A2F") if position == 3 else TEAL if column == 3 else BLUE
                self._box(c, x, y, width, 10 * mm, entry, fill=palette, stroke=ink, size=7.2)
                if column < 3 and position < 3:
                    self._arrow(c, x + width, y + 5 * mm, xs[column + 1], y + 5 * mm, color=ink)

    def _draw_javascript_index_workflow(self, c):
        turkish = self.language == "tr"
        headings = ("Kayıt dizisi", "Kimlik dizini", "Arama sonucu") if turkish else (
            "Event records", "ID index", "Lookup result"
        )
        columns = [
            ["studio · 2", "concert · 0", "garden · 5"],
            [f'"{key}" → {key}' for key in ("studio", "concert", "garden")],
            ['get("garden") → 5', 'get("concert") → 0', 'get("missing") → yok' if turkish else 'get("missing") → missing'],
        ]
        xs, ws = self._horizontal_layout([43, 43, 49], left_mm=7, right_mm=7)
        fills, strokes = (PALE_BLUE, PALE_GOLD, PALE_TEAL), (BLUE, HexColor("#B06A2F"), TEAL)
        for i, (title, rows, x, width) in enumerate(zip(headings, columns, xs, ws)):
            center = x + width / 2
            c.setStrokeColor(strokes[i])
            c.setFillColor(fills[i])
            c.setLineWidth(1)
            if i == 0:
                c.roundRect(center - 6 * mm, 69 * mm, 12 * mm, 9 * mm, 1.5 * mm, fill=1, stroke=1)
                for gap in (72, 75):
                    c.line(center - 3.5 * mm, gap * mm, center + 3.5 * mm, gap * mm)
            elif i == 1:
                for y in (70, 74, 78):
                    c.ellipse(center - 5 * mm, (y - 1.5) * mm, center + 5 * mm, (y + 1.5) * mm, fill=1, stroke=1)
            else:
                c.circle(center - mm, 75 * mm, 3.5 * mm, fill=1, stroke=1)
                c.line(center + 1.5 * mm, 72.5 * mm, center + 5.5 * mm, 68.5 * mm)
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.9)
            c.drawCentredString(center, 62 * mm, self._t(title))
            for j, row in enumerate(rows):
                self._box(c, x, (46 - j * 13) * mm, width, 9.5 * mm, row, fill=fills[i], stroke=strokes[i], size=6.8)
            if i < 2:
                self._arrow(c, x + width, 38 * mm, xs[i + 1], 38 * mm, color=strokes[i])
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6.8)
        detail = "Dizin, kayıtların başvurularını saklar." if turkish else "The index keeps references to the records."
        c.drawCentredString(self.width / 2, 12 * mm, self._t(detail))

    def _draw_javascript_state_identity(self, c):
        turkish = self.language == "tr"
        records = ("Yayımlanan kayıt", "Sığ kopya", "Yol kopyası", "Anlık kopya") if turkish else (
            "Published record", "Shallow copy", "Path copy", "Snapshot"
        )
        room_labels = ("Ortak oda", "Düzenlenen oda", "Kopyalanan oda") if turkish else (
            "Shared room", "Edited room", "Snapshot room"
        )
        xs, widths = self._horizontal_layout([35] * 4)
        centers = [x + width / 2 for x, width in zip(xs, widths)]
        room_centers = [(centers[0] + centers[1]) / 2, centers[2], centers[3]]
        room_width = 35 * mm
        for label, x, width in zip(records, xs, widths):
            self._box(c, x, 48 * mm, width, 12 * mm, label, size=7.4)
        for i, (center, label, room) in enumerate(zip(room_centers, room_labels, ("Lab C", "Lab B", "Lab A"))):
            stroke = HexColor("#B06A2F") if i == 0 else TEAL
            self._box(c, center - room_width / 2, 17 * mm, room_width, 14 * mm, room,
                      fill=PALE_GOLD if i == 0 else PALE_TEAL, stroke=stroke, size=8.2)
            c.setFillColor(INK)
            c.setFont("BookSans", 6.7)
            c.drawCentredString(center, 12 * mm, label)
        for source, target in zip(centers, (room_centers[0], *room_centers)):
            self._arrow(c, source, 48 * mm, target, 31 * mm)

    def _draw_javascript_schedule_flow(self, c):
        turkish = self.language == "tr"
        top = ("Başlık ve sorgu", "NFC + tr-TR", "Özgün başlık") if turkish else (
            "Title and query", "NFC + tr-TR", "Original title"
        )
        bottom = ("UTC zaman damgası", "Bir an", "İki yerel gösterim") if turkish else (
            "UTC timestamp", "One instant", "Two clock readings"
        )
        rows = [
            (top, ("İLETİŞİM / iletişim", "iletişim / iletişim", "İLETİŞİM Atölyesi"), 55),
            (bottom, ("2026-12-16T22:30:00Z", "Date", "UTC 22:30 · İstanbul 01:30"), 23),
        ]
        positions, widths = self._horizontal_layout([47, 43, 53], left_mm=7, right_mm=7)
        for titles, labels, y in rows:
            for i, (x, width, title, label) in enumerate(zip(positions, widths, titles, labels)):
                fill = (PALE_BLUE, PALE_GOLD, PALE_TEAL)[i]
                stroke = (BLUE, HexColor("#B06A2F"), TEAL)[i]
                self._box(c, x, y * mm, width, 15 * mm, title, fill=fill, stroke=stroke, size=7.2)
                c.setFillColor(INK)
                c.setFont("BookSans", 6.5)
                c.drawCentredString(x + width / 2, (y - 5) * mm, label)
                if i < 2:
                    self._arrow(c, x + width, (y + 7.5) * mm, positions[i + 1], (y + 7.5) * mm)

    def _draw_javascript_import_flow(self, c):
        turkish = self.language == "tr"
        stages = ("JSON metni", "Ayrıştır", "Kayıtları doğrula", "Listeyi değiştir") if turkish else (
            "JSON text", "Parse", "Validate records", "Replace list"
        )
        positions, widths = self._horizontal_layout([30, 31, 40, 37], left_mm=7, right_mm=7)
        centers = [x + width / 2 for x, width in zip(positions, widths)]
        for i, (label, x, width) in enumerate(zip(stages, positions, widths)):
            self._box(c, x, 51 * mm, width, 14 * mm, label,
                      fill=PALE_TEAL if i == 3 else PALE_BLUE, size=7.2)
            if i < 3:
                self._arrow(c, x + width, 58 * mm, positions[i + 1], 58 * mm)

        failure_labels = ("Sözdizimi hatası", "Sözleşme hatası") if turkish else (
            "Syntax failure", "Contract failure"
        )
        left, right = centers[1:3]
        accent = HexColor("#B06A2F")
        self._box(c, left - 19 * mm, 16 * mm, right - left + 38 * mm, 12 * mm,
                  "Önceki listeyi koru" if turkish else "Keep the current list",
                  fill=PALE_GOLD, stroke=accent, size=7.5)
        for center, label, dx in zip((left, right), failure_labels, (-3, 3)):
            self._arrow(c, center, 51 * mm, center, 28 * mm, color=accent)
            c.setFillColor(INK)
            c.setFont("BookSans", 6.6)
            if dx < 0:
                c.drawRightString(center + dx * mm, 39 * mm, label)
            else:
                c.drawString(center + dx * mm, 39 * mm, label)

    def _draw_javascript_room_pattern(self, c):
        turkish = self.language == "tr"
        headings = ("Bina", "Kat", "Derslik") if turkish else ("Building", "Floor", "Room")
        limits = ("EN veya SC", "0–4", "01–30") if turkish else ("EN or SC", "0–4", "01–30")
        positions, widths = self._horizontal_layout([47, 47, 47], left_mm=9, right_mm=9)
        colors = (PALE_BLUE, PALE_GOLD, PALE_TEAL)
        c.setFillColor(NAVY)
        c.setFont("BookSans-Bold", 10)
        c.drawCentredString(self.width / 2, 63 * mm, "EN-203")
        for x, width, heading, fragment, part, limit, fill in zip(
            positions, widths, headings, ("[A-Z]{2}", "[0-9]", "[0-9]{2}"),
            ("EN", "2", "03"), limits, colors,
        ):
            center = x + width / 2
            self._box(c, x, 33 * mm, width, 14 * mm, f"{heading} · {part}", fill=fill, size=8)
            c.setFillColor(INK)
            c.setFont("BookMono", 7.4)
            c.drawCentredString(center, 52 * mm, fragment)
            c.setFont("BookSans", 6.9)
            c.drawCentredString(center, 24 * mm, limit)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6.6)
        note = "Desen alanları ayırır. Alt satır kampüs sınırlarını gösterir." if turkish else (
            "The pattern extracts each field. The bottom row gives the campus limits."
        )
        c.drawCentredString(self.width / 2, 14 * mm, note)

    def _draw_javascript_live_import(self, c):
        turkish = self.language == "tr"
        xs, widths = self._horizontal_layout([47, 47, 47], left_mm=9, right_mm=9)
        centers = [x + width / 2 for x, width in zip(xs, widths)]
        live_center = (centers[0] + centers[1]) / 2
        self._box(c, live_center - 31 * mm, 49 * mm, 62 * mm, 15 * mm,
                  "seat-pool.js   remaining: 2 → 1", fill=PALE_TEAL, size=7.7)
        for center in centers[:2]:
            self._arrow(c, live_center, 49 * mm, center, 33 * mm, color=TEAL)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6.9)
        c.drawCentredString(live_center, 36 * mm, "canlı okuma" if turkish else "live read")
        c.drawCentredString(centers[2], 38 * mm, "açılışta okunan sayı" if turkish else "saved at startup")
        readers = [
            ("module-workshop.js", "remaining = 1"),
            ("seat-summary.js", "remaining = 1"),
            ("module-workshop.js", "openingCount = 2"),
        ]
        for x, width, (file, value), fill in zip(xs, widths, readers, (PALE_BLUE, PALE_BLUE, PALE_GOLD)):
            self._box(c, x, 19 * mm, width, 14 * mm, file, fill=fill, size=7.4)
            c.setFillColor(INK)
            c.setFont("BookMono", 7.4)
            c.drawCentredString(x + width / 2, 11 * mm, value)

    def _draw_javascript_programme_tree(self, c):
        turkish = self.language == "tr"
        labels = ("Mühendislik", "Sanat", "Robotik Gecesi", "Web Atölyesi", "Kampüs Orkestrası") if turkish else (
            "Engineering", "Arts", "Robotics Night", "Web Clinic", "Campus Orchestra"
        )
        leaf_xs, leaf_widths = self._horizontal_layout([45, 45, 45], left_mm=8, right_mm=8)
        leaf_centers = [x + width / 2 for x, width in zip(leaf_xs, leaf_widths)]
        group_centers = ((leaf_centers[0] + leaf_centers[1]) / 2, leaf_centers[2])
        root_center = sum(group_centers) / 2
        self._box(c, root_center - 25 * mm, 69 * mm, 50 * mm, 12 * mm,
                  "Campus Hub · 5", fill=PALE_TEAL, size=8.2)
        for center, name, count in zip(group_centers, labels[:2], (5, 0)):
            self._box(c, center - 23 * mm, 43 * mm, 46 * mm, 12 * mm,
                      f"{name} · {count}", fill=PALE_BLUE, size=7.8)
            self._arrow(c, root_center, 69 * mm, center, 55 * mm)
        for i, (x, width, name, count) in enumerate(zip(leaf_xs, leaf_widths, labels[2:], (3, 2, 0))):
            self._box(c, x, 19 * mm, width, 12 * mm, f"{name} · {count}", fill=PALE_GOLD, size=7.2)
            self._arrow(c, group_centers[i // 2], 43 * mm, leaf_centers[i], 31 * mm)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6.9)
        c.drawCentredString(self.width / 2, 11 * mm,
                            "Kutulardaki sayılar çağrıların döndürdüğü boş yerlerdir." if turkish else
                            "Each box shows the seat count returned by that call.")

    def _draw_javascript_price_flow(self, c):
        turkish = self.language == "tr"
        titles = ("Girdi metni", "Kuruşla hesap", "Yerel gösterim") if turkish else (
            "Input text", "Calculate in kuruş", "Locale display"
        )
        labels = ('"19.95" · "3"', "1995n × 3n = 5985n", "59.85 / 59,85")
        notes = ("Ücret ve miktarı doğrula", "Tamsayıları çarp", "Para birimini biçimlendir") if turkish else (
            "Validate price and quantity", "Multiply integers", "Format the currency"
        )
        xs, widths = self._horizontal_layout([45, 47, 43], left_mm=8, right_mm=8)
        for index, (x, width, title, label, note, fill) in enumerate(zip(
            xs, widths, titles, labels, notes, (PALE_BLUE, PALE_GOLD, PALE_TEAL),
        )):
            center = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.4)
            c.drawCentredString(center, 52 * mm, title)
            self._box(c, x, 28 * mm, width, 17 * mm, label, fill=fill, size=7.1)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 6.6)
            c.drawCentredString(center, 17 * mm, note)
            if index < 2:
                self._arrow(c, x + width, 36.5 * mm, xs[index + 1], 36.5 * mm)

    def _draw_javascript_ledger_flow(self, c):
        turkish = self.language == "tr"
        titles = ("Açık yöntem", "Özel durum", "Okuyucu") if turkish else (
            "Public method", "Private state", "Getter"
        )
        labels = ("ledger.reserve(2)", "#registered: 1 → 3", "ledger.remaining → 1")
        notes = ("İstek boş yerlere sığar", "#capacity = 4", "4 - 3 = 1") if turkish else (
            "Request fits available seats", "#capacity = 4", "4 - 3 = 1"
        )
        xs, widths = self._horizontal_layout([45, 47, 43], left_mm=8, right_mm=8)
        for index, (x, width, title, label, note, fill) in enumerate(zip(
            xs, widths, titles, labels, notes, (PALE_BLUE, PALE_GOLD, PALE_TEAL),
        )):
            center = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.4)
            c.drawCentredString(center, 52 * mm, title)
            self._box(c, x, 28 * mm, width, 17 * mm, label, fill=fill, size=7.1)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 6.6)
            c.drawCentredString(center, 17 * mm, note)
            if index < 2:
                self._arrow(c, x + width, 36.5 * mm, xs[index + 1], 36.5 * mm)

    def _draw_javascript_ranking_tie(self, c):
        turkish = self.language == "tr"
        titles = ("Girdide eşit ikili", "Yalnızca boş yer", "Boş yer, sonra kimlik") if turkish else (
            "Tied pair in input", "Seats only", "Seats, then identifier"
        )
        notes = ("Girdi sırası korunur", "Kimlik A'yı öne alır") if turkish else (
            "Keeps input order", "Identifier places A first"
        )
        boxes = (
            (10, 34, 49, "B (2), A (2)", PALE_BLUE),
            (101, 48, 57, "B (2), A (2)", PALE_GOLD),
            (101, 17, 57, "A (2), B (2)", PALE_TEAL),
        )
        for (x, y, width, label, fill), title in zip(boxes, titles):
            self._box(c, x * mm, y * mm, width * mm, 13 * mm, label, fill=fill, size=8)
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.4)
            c.drawCentredString((x + width / 2) * mm, (y + 17) * mm, title)
        for y, note in zip((54.5, 23.5), notes):
            self._arrow(c, 59 * mm, 40.5 * mm, 101 * mm, y * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 6.2)
            label_y = 57 if y > 40.5 else 21
            c.drawCentredString(80 * mm, label_y * mm, note)

    def _draw_javascript_roster_overlap(self, c):
        turkish = self.language == "tr"
        left = self.width / 2 - 22 * mm
        right = self.width / 2 + 22 * mm
        middle = self.width / 2
        y, radius = 40 * mm, 30 * mm
        for center, fill in ((left, PALE_BLUE), (right, PALE_GOLD)):
            c.setFillColor(fill)
            c.circle(center, y, radius, fill=1, stroke=0)
        c.saveState()
        overlap = c.beginPath()
        overlap.circle(left, y, radius)
        c.clipPath(overlap, stroke=0, fill=0)
        c.setFillColor(PALE_TEAL)
        c.circle(right, y, radius, fill=1, stroke=0)
        c.restoreState()
        for center, color in ((left, BLUE), (right, HexColor("#A95B1F"))):
            c.setStrokeColor(color)
            c.setLineWidth(.8)
            c.circle(center, y, radius, fill=0, stroke=1)
        titles = ("Atölyeye kayıtlı", "Eğitimi tamamlamış") if turkish else (
            "Registered for workshop", "Completed training"
        )
        c.setFillColor(NAVY)
        c.setFont("BookSans-Bold", 8)
        for center, title in zip((left, right), titles):
            c.drawCentredString(center, 76 * mm, title)
        labels = ("Eğitim bekliyor", "Uygun", "Kaydı yok") if turkish else (
            "Awaiting training", "Eligible", "No registration"
        )
        centers = (middle - 34 * mm, middle, middle + 34 * mm)
        for center, label, ids in zip(centers, labels, (("S-02", "S-05"), ("S-01", "S-03"), ("S-04",))):
            c.setFillColor(INK)
            c.setFont("BookSans-Bold", 7.1)
            c.drawCentredString(center, 47 * mm, label)
            c.setFont("BookMono", 7.2)
            for index, identifier in enumerate(ids):
                c.drawCentredString(center, (39 - index * 6) * mm, identifier)

    def _draw_javascript_preview_cause(self, c):
        turkish = self.language == "tr"
        titles = ("Kayıt defteri yapıcısı", "Önizleme işlemi", "Arayüz sınırı") if turkish else (
            "Ledger constructor", "Preview operation", "Interface boundary"
        )
        labels = ("RangeError", "PreviewError", "{ ok: false }")
        notes = ("Kapasite 0", "cause: RangeError", "Bilinen hata") if turkish else (
            "Capacity 0", "cause: RangeError", "Recognized failure"
        )
        xs, widths = self._horizontal_layout([45, 47, 43], left_mm=8, right_mm=8)
        for index, (x, width, title, label, note, fill) in enumerate(zip(
            xs, widths, titles, labels, notes, (PALE_GOLD, PALE_BLUE, PALE_TEAL),
        )):
            center = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.4)
            c.drawCentredString(center, 68 * mm, title)
            self._box(c, x, 46 * mm, width, 15 * mm, label, fill=fill, size=7.7)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 6.7)
            c.drawCentredString(center, 37 * mm, note)
            if index < 2:
                self._arrow(c, x + width, 53.5 * mm, xs[index + 1], 53.5 * mm)
        x = xs[-1]
        center = x + widths[-1] / 2
        self._box(c, xs[0], 12 * mm, x + widths[-1] - xs[0], 13 * mm,
                  "finally   setBusy(false)", fill=PALE_TEAL, size=7.5)
        self._arrow(c, center, 33 * mm, center, 25 * mm)

    def _draw_javascript_deadline_boundary(self, c):
        turkish = self.language == "tr"
        titles = ("1 ms önce", "Bitiş anı", "1 ms sonra") if turkish else (
            "1 ms before", "At the deadline", "1 ms after"
        )
        states = ("Açık", "Kapalı", "Kapalı") if turkish else ("Open", "Closed", "Closed")
        notes = ("now < deadline", "now === deadline", "now > deadline")
        xs, widths = self._horizontal_layout([42, 45, 42], left_mm=8, right_mm=8)
        axis_y = 22 * mm
        self._arrow(c, 11 * mm, axis_y, self.width - 11 * mm, axis_y)
        for x, width, title, state, note, fill in zip(
            xs, widths, titles, states, notes, (PALE_TEAL, PALE_GOLD, PALE_BLUE),
        ):
            center = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.8)
            c.drawCentredString(center, 58 * mm, title)
            self._box(c, x, 37 * mm, width, 15 * mm, state, fill=fill, size=8.2)
            c.setStrokeColor(TEAL)
            c.setLineWidth(.65)
            c.line(center, 37 * mm, center, axis_y)
            c.setFillColor(TEAL)
            c.circle(center, axis_y, 1.25 * mm, fill=1, stroke=0)
            c.setFillColor(MUTED)
            c.setFont("BookMono", 6.7)
            c.drawCentredString(center, 12 * mm, note)

    def _draw_javascript_loop_closure(self, c):
        turkish = self.language == "tr"
        headings = ("var · ortak dizin", "let · yineleme başına dizin") if turkish else (
            "var · shared index", "let · per-iteration index"
        )
        captions = ("Tek bağlama", "Üç ayrı bağlama") if turkish else (
            "One binding", "Three separate bindings"
        )
        group_centers = (self.width / 4, self.width * 3 / 4)
        for group, (center, heading, caption) in enumerate(zip(group_centers, headings, captions)):
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 8.2)
            c.drawCentredString(center, 65 * mm, heading)
            slots = (center - 22 * mm, center, center + 22 * mm)
            for index, slot in enumerate(slots):
                self._box(c, slot - 9 * mm, 44 * mm, 18 * mm, 12 * mm,
                          f"f{index}()", fill=PALE_BLUE, size=7.2)
            if group == 0:
                self._box(c, center - 25 * mm, 17 * mm, 50 * mm, 13 * mm,
                          "index = 3", fill=PALE_GOLD, size=7.4)
                for index, slot in enumerate(slots):
                    self._arrow(c, slot, 44 * mm, center + (index - 1) * 9 * mm, 30 * mm)
            else:
                for index, slot in enumerate(slots):
                    self._box(c, slot - 10 * mm, 17 * mm, 20 * mm, 13 * mm,
                              f"index = {index}", fill=PALE_TEAL, size=6.6)
                    self._arrow(c, slot, 44 * mm, slot, 30 * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 6.7)
            c.drawCentredString(center, 9 * mm, caption)

    def _draw_javascript_seat_cache(self, c):
        columns = (
            ("İlk okuma", "Nesne 1 · 5 / 8 kayıt", "İlk kez", "Girdi yok", "Hesapla", "3 boş yer"),
            ("Yerinde kayıt ekle", "Nesne 1 · 6 / 8 kayıt", "Aynı anahtar", "Girdi var", "Önbellekten oku", "3 · eski değer"),
            ("Yeni nesneyle kayıt ekle", "Nesne 2 · 7 / 8 kayıt", "Yeni anahtar", "Girdi yok", "Hesapla", "1 boş yer"),
        ) if self.language == "tr" else (
            ("First read", "Object 1 · 5 of 8 registered", "First lookup", "Cache miss", "Calculate", "3 seats left"),
            ("Register in place", "Object 1 · 6 of 8 registered", "Same key", "Cache hit", "Read entry", "3 · stale value"),
            ("Register with a new record", "Object 2 · 7 of 8 registered", "New key", "Cache miss", "Calculate", "1 seat left"),
        )
        xs, widths = self._horizontal_layout([48, 48, 48])
        for i, ((title, record, lookup, result, action, value), x, width) in enumerate(zip(columns, xs, widths)):
            middle = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.4)
            c.drawCentredString(middle, 82 * mm, title)
            self._box(c, x, 62 * mm, width, 14 * mm, record, size=7.1)
            self._box(c, x, 37 * mm, width, 14 * mm, result, fill=PALE_GOLD, size=7.1)
            self._box(c, x, 12 * mm, width, 14 * mm, value,
                      fill=PALE_GOLD if i == 1 else PALE_TEAL, size=7.1)
            arrow_x = x + 10 * mm
            self._arrow(c, arrow_x, 62 * mm, arrow_x, 51 * mm)
            self._arrow(c, arrow_x, 37 * mm, arrow_x, 26 * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7)
            c.drawString(x + 15 * mm, 55 * mm, lookup)
            c.drawString(x + 15 * mm, 30 * mm, action)

    def _draw_javascript_room_grouping(self, c):
        turkish = self.language == "tr"
        source = (
            "3 etkinlik · ENG-101, ENG-101 kopyası, SCI-101" if turkish
            else "3 events · ENG-101, ENG-101 copy, SCI-101"
        )
        columns = (
            ("Salon adı", "room.name", "Anahtara göre grupla", "1 grup · Lab 1"),
            ("Salon nesnesi", "room", "Anahtara göre grupla", "3 grup · Her nesneye ayrı"),
            ("Salon kodu", "room.code", "Anahtara göre grupla", "2 grup · ENG-101 ve SCI-101"),
        ) if turkish else (
            ("Room name", "room.name", "Group by key", "1 group · Lab 1"),
            ("Room object", "room", "Group by key", "3 groups · One per object"),
            ("Room code", "room.code", "Group by key", "2 groups · ENG-101 and SCI-101"),
        )
        xs, widths = self._horizontal_layout([48, 48, 48])
        self._box(c, 6 * mm, 76 * mm, self.width - 12 * mm, 12 * mm, source,
                  fill=PALE_BLUE, size=8)
        for (title, field, action, output), x, width in zip(columns, xs, widths):
            middle = x + width / 2
            self._arrow(c, middle, 76 * mm, middle, 66 * mm)
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.3)
            c.drawCentredString(middle, 61 * mm, title)
            self._box(c, x, 42 * mm, width, 13 * mm, field, fill=PALE_GOLD, size=7.9)
            self._arrow(c, x + 8 * mm, 42 * mm, x + 8 * mm, 24 * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7)
            c.drawString(x + 13 * mm, 31 * mm, action)
            self._box(c, x, 10 * mm, width, 14 * mm, output, fill=PALE_TEAL, size=6.9)

    def _draw_javascript_room_lookup(self, c):
        turkish = self.language == "tr"
        source = "Etkinlik kodları" if turkish else "Event room codes"
        labels = (
            ("Tekrarlanan tarama", "Her kodda başa dön", "1 + 2 + 1 + 2 = 6 karşılaştırma"),
            ("Dizinli arama", "Map'e 2 salon ekle", "4 etkinlik için 4 arama"),
        ) if turkish else (
            ("Repeated scan", "Restart for each code", "1 + 2 + 1 + 2 = 6 comparisons"),
            ("Indexed lookup", "Build a Map with 2 rooms", "4 events make 4 lookups"),
        )
        self._box(c, 6 * mm, 69 * mm, self.width - 12 * mm, 13 * mm,
                  f"{source} · ENG-101, SCI-101, ENG-101, ART-201", size=8)
        xs, widths = self._horizontal_layout([69, 69])
        for (title, operation, result), x, width in zip(labels, xs, widths):
            middle = x + width / 2
            self._arrow(c, middle, 69 * mm, middle, 61 * mm)
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 8)
            c.drawCentredString(middle, 56 * mm, title)
            self._box(c, x, 39 * mm, width, 13 * mm, operation, fill=PALE_GOLD, size=7.8)
            self._arrow(c, middle, 39 * mm, middle, 33 * mm)
            self._box(c, x, 20 * mm, width, 13 * mm, result, fill=PALE_TEAL, size=7.8)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 7.1)
        c.drawCentredString(self.width / 2, 12 * mm,
                            "ART-201 · Eşleşme yok, etkinlik korunur" if turkish
                            else "ART-201 · No match, event stays in the result")

    def _draw_javascript_clock_transition(self, c):
        rows = (
            ("8 Mart 2026 · Atlanan saat", "06:59Z · 01.59 (−05:00)",
             "07:00Z · 03.00 (−04:00)", "1 dakika geçti"),
            ("1 Kasım 2026 · Tekrarlanan saat", "05:30Z · 01.30 (−04:00)",
             "06:30Z · 01.30 (−05:00)", "60 dakika geçti"),
        ) if self.language == "tr" else (
            ("8 March 2026 · Spring gap", "06:59Z · 01:59 (−05:00)",
             "07:00Z · 03:00 (−04:00)", "1 elapsed minute"),
            ("1 November 2026 · Autumn overlap", "05:30Z · 01:30 (−04:00)",
             "06:30Z · 01:30 (−05:00)", "60 elapsed minutes"),
        )
        xs, widths = self._horizontal_layout([56, 56])
        for (title, start, end, elapsed), bottom in zip(rows, (53, 18)):
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 8.3)
            c.drawCentredString(self.width / 2, (bottom + 24) * mm, title)
            self._box(c, xs[0], bottom * mm, widths[0], 14 * mm, start, size=7.8)
            self._box(c, xs[1], bottom * mm, widths[1], 14 * mm, end, fill=PALE_TEAL, size=7.8)
            self._arrow(c, xs[0] + widths[0], (bottom + 5) * mm, xs[1], (bottom + 5) * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7.3)
            c.drawCentredString(self.width / 2, (bottom + 9) * mm, elapsed)

    def _draw_javascript_event_edit(self, c):
        turkish = self.language == "tr"
        columns = (
            ("Alan gönderilmedi", "{}", "Anahtar yok", "Mevcut notu koru"),
            ("Kaldırma talimatı", '{"note": null}', "Anahtar var", "Notu null olarak sakla"),
            ("Boş metin ataması", '{"note": ""}', "Anahtar var", "Boş metni sakla"),
        ) if turkish else (
            ("Field omitted", "{}", "No own key", "Keep current note"),
            ("Clear requested", '{"note": null}', "Own key present", "Store null"),
            ("Empty text sent", '{"note": ""}', "Own key present", "Store the empty string"),
        )
        xs, widths = self._horizontal_layout([48, 48, 48])
        for (title, text, check, effect), x, width in zip(columns, xs, widths):
            middle = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 8)
            c.drawCentredString(middle, 71 * mm, title)
            self._box(c, x, 51 * mm, width, 14 * mm, text, fill=PALE_BLUE, size=8)
            self._arrow(c, x + 8 * mm, 51 * mm, x + 8 * mm, 34 * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7)
            c.drawString(x + 13 * mm, 41 * mm, check)
            self._box(c, x, 20 * mm, width, 14 * mm, effect, fill=PALE_TEAL, size=7.8)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 7.2)
        c.drawCentredString(self.width / 2, 12 * mm,
                            "Etkinliği değiştirmeden önce bütün alanları doğrula" if turkish
                            else "Validate all fields before replacing the event")

    def _draw_javascript_title_length(self, c):
        turkish = self.language == "tr"
        columns = (
            ("A ve aksan", "A + U+0301", "2 nokta · 2 birim", "3 bayt"),
            ("Uzman emojisi", "Kadın + ZWJ + bilgisayar", "3 nokta · 5 birim", "11 bayt"),
            ("Bilet", "U+1F39F", "1 nokta · 2 birim", "4 bayt"),
            ("Ünlem", "U+0021", "1 nokta · 1 birim", "1 bayt"),
        ) if turkish else (
            ("A with acute", "A + U+0301", "2 points · 2 units", "3 bytes"),
            ("Technologist", "Woman + ZWJ + laptop", "3 points · 5 units", "11 bytes"),
            ("Ticket", "U+1F39F", "1 point · 2 units", "4 bytes"),
            ("Exclamation", "U+0021", "1 point · 1 unit", "1 byte"),
        )
        xs, widths = self._horizontal_layout([36, 42, 33, 33])
        c.setFillColor(NAVY)
        c.setFont("BookSans-Bold", 9)
        c.drawCentredString(self.width / 2, 76 * mm,
                            "Her sütun bir grafem kümesidir" if turkish
                            else "Each column contains one grapheme cluster")
        for (title, sequence, count, encoded), x, width in zip(columns, xs, widths):
            middle = x + width / 2
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 7.7)
            c.drawCentredString(middle, 64 * mm, title)
            self._box(c, x, 45 * mm, width, 14 * mm, sequence, size=7)
            self._arrow(c, middle, 45 * mm, middle, 37 * mm)
            self._box(c, x, 24 * mm, width, 13 * mm, count, fill=PALE_TEAL, size=7.2)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7.3)
            c.drawCentredString(middle, 17 * mm, encoded)

    def _draw_javascript_text_replacement(self, c):
        turkish = self.language == "tr"
        source = ("Eşleşme A.1 · Yeni metin [$&]" if turkish
                  else "Match A.1 · Replacement text [$&]")
        lanes = (
            ("Dizge şablonu", "[$&] işaretini yorumla", "[A.1]"),
            ("Geri çağırım", "Dönen dizgeyi aynen ekle", "[$&]"),
        ) if turkish else (
            ("String template", "Expand the match token", "[A.1]"),
            ("Replacement callback", "Insert the returned string", "[$&]"),
        )
        self._box(c, 6 * mm, 68 * mm, self.width - 12 * mm, 13 * mm, source,
                  fill=PALE_BLUE, size=8.6)
        xs, widths = self._horizontal_layout([68, 68])
        for (title, action, result), x, width in zip(lanes, xs, widths):
            middle = x + width / 2
            self._arrow(c, middle, 68 * mm, middle, 60 * mm)
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 8)
            c.drawCentredString(middle, 54 * mm, title)
            self._box(c, x, 34 * mm, width, 14 * mm, action, fill=PALE_GOLD, size=8)
            self._arrow(c, middle, 34 * mm, middle, 27 * mm)
            self._box(c, x, 13 * mm, width, 14 * mm, result, fill=PALE_TEAL, size=9)

    def _draw_javascript_module_order(self, c):
        turkish = self.language == "tr"
        titles = ("Erken okuma", "Sonraki çağrı", "Ortak bağımlılık") if turkish else (
            "Early read", "Later call", "Shared dependency"
        )
        rows = (
            ("eager-plan.js", "eager-summary.js", "remaining", True),
            ("deferred-plan.js", "deferred-summary.js", "readRemaining", True),
            ("independent-summary.js", "capacity.js", "capacity", False),
        )
        xs, widths = self._horizontal_layout([48, 48])
        middle = self.width / 2
        x_left = xs[0] + widths[0]
        x_right = xs[1]
        for title, (left, right, name, cycle), bottom in zip(titles, rows, (79, 47, 15)):
            c.setFillColor(NAVY)
            c.setFont("BookSans-Bold", 8.1)
            c.drawCentredString(middle, (bottom + 21) * mm, title)
            self._box(c, xs[0], bottom * mm, widths[0], 15 * mm, left, size=7.9)
            self._box(c, xs[1], bottom * mm, widths[1], 15 * mm, right,
                      fill=PALE_GOLD if cycle else PALE_TEAL, size=7.9)
            top_y = (bottom + 11) * mm
            self._arrow(c, x_left, top_y, x_right, top_y)
            if cycle:
                lower_y = (bottom + 3) * mm
                self._arrow(c, x_right, lower_y, x_left, lower_y, color=BLUE)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7.1)
            c.drawCentredString(middle, (bottom + 13) * mm,
                                f"{name} içe aktarılır" if turkish else f"imports {name}")
            if cycle:
                c.drawCentredString(middle, (bottom + 5) * mm,
                                    "capacity içe aktarılır" if turkish else "imports capacity")

    def _draw_dom_source_live_tree(self, c):
        xs, ws = self._horizontal_layout([44, 52, 44], left_mm=7, right_mm=7)
        labels = [("HTML source", "characters on disk"), ("Live DOM tree", "objects in memory"), ("Rendered page", "pixels and controls")]
        for i, ((title, detail), x, w) in enumerate(zip(labels, xs, ws)):
            self._box(c, x, 35 * mm, w, 18 * mm, title, fill=[PALE_BLUE, PALE_GOLD, PALE_TEAL][i], stroke=[BLUE, HexColor("#B06A2F"), TEAL][i], size=6.2)
            c.setFillColor(MUTED); c.setFont("BookSans", 5.0); c.drawCentredString(x + w / 2, 28 * mm, self._t(detail))
            if i < 2: self._arrow(c, x + w, 44 * mm, xs[i + 1], 44 * mm)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.7)
        c.drawCentredString(self.width / 2, 15 * mm, self._t("A DOM mutation changes memory and rendering, not the saved source file"))

    def _draw_dom_interface_map(self, c):
        self._box(c, 67 * mm, 54 * mm, 38 * mm, 12 * mm, "Node", fill=PALE_GOLD, stroke=HexColor("#B06A2F"))
        self._box(c, 28 * mm, 30 * mm, 45 * mm, 13 * mm, "Element", fill=PALE_BLUE, stroke=BLUE)
        self._box(c, 99 * mm, 30 * mm, 45 * mm, 13 * mm, "Text", fill=WHITE, stroke=NAVY)
        self._box(c, 28 * mm, 12 * mm, 45 * mm, 11 * mm, "HTMLElement", fill=PALE_TEAL, stroke=TEAL, size=6.2)
        self._arrow(c, 86 * mm, 54 * mm, 51 * mm, 43 * mm); self._arrow(c, 86 * mm, 54 * mm, 121 * mm, 43 * mm); self._arrow(c, 51 * mm, 30 * mm, 51 * mm, 23 * mm)

    def _draw_safe_dom_content(self, c):
        self._box(c, 7 * mm, 42 * mm, 42 * mm, 14 * mm, "Untrusted string", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.0)
        self._box(c, 66 * mm, 46 * mm, 42 * mm, 14 * mm, "textContent", fill=PALE_TEAL, stroke=TEAL, size=6.2)
        self._box(c, 66 * mm, 20 * mm, 42 * mm, 14 * mm, "innerHTML", fill=HexColor("#FBE9E7"), stroke=HexColor("#B85C4A"), size=6.2)
        self._box(c, 125 * mm, 46 * mm, 39 * mm, 14 * mm, "Text node", fill=PALE_TEAL, stroke=TEAL, size=6.2)
        self._box(c, 125 * mm, 20 * mm, 39 * mm, 14 * mm, "HTML parser", fill=HexColor("#FBE9E7"), stroke=HexColor("#B85C4A"), size=6.2)
        self._arrow(c, 49 * mm, 49 * mm, 66 * mm, 53 * mm, color=TEAL); self._arrow(c, 49 * mm, 49 * mm, 66 * mm, 27 * mm, color=HexColor("#B85C4A")); self._arrow(c, 108 * mm, 53 * mm, 125 * mm, 53 * mm, color=TEAL); self._arrow(c, 108 * mm, 27 * mm, 125 * mm, 27 * mm, color=HexColor("#B85C4A"))
        c.setFillColor(MUTED); c.setFont("BookSans", 4.9); c.drawCentredString(144.5 * mm, 13 * mm, self._t("requires trusted/sanitized markup"))

    def _draw_state_render_loop(self, c):
        xs, ws = self._horizontal_layout([33, 35, 38, 35], left_mm=7, right_mm=7)
        labels = ["User input", "Event handler", "New state", "render() / DOM"]
        for i, (x, w, label) in enumerate(zip(xs, ws, labels)):
            self._box(c, x, 37 * mm, w, 16 * mm, label, fill=[PALE_BLUE, PALE_GOLD, PALE_TEAL, PALE_BLUE][i], stroke=[BLUE, HexColor("#B06A2F"), TEAL, BLUE][i], size=5.8)
            if i < 3: self._arrow(c, x + w, 45 * mm, xs[i + 1], 45 * mm)
        self._arrow(c, xs[3] + ws[3] / 2, 34 * mm, xs[0] + ws[0] / 2, 24 * mm, color=NAVY)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.2); c.drawCentredString(self.width / 2, 15 * mm, self._t("The updated interface enables the next observable interaction"))

    def _draw_event_propagation(self, c):
        boxes = [("window / document", 15, 60, 142), ("main", 28, 45, 116), ("event list", 42, 30, 88), ("button target", 57, 15, 58)]
        for label, x, y, w in boxes: self._box(c, x * mm, y * mm, w * mm, 10 * mm, label, fill=WHITE if "target" not in label else PALE_GOLD, stroke=BLUE if "target" not in label else HexColor("#B06A2F"), size=5.7)
        self._arrow(c, 18 * mm, 58 * mm, 53 * mm, 25 * mm, color=TEAL)
        self._arrow(c, 119 * mm, 25 * mm, 153 * mm, 58 * mm, color=HexColor("#B06A2F"))
        c.setFillColor(TEAL); c.setFont("BookSans-Bold", 5.2); c.drawString(20 * mm, 49 * mm, self._t("CAPTURE down"))
        c.setFillColor(HexColor("#B06A2F")); c.drawRightString(151 * mm, 49 * mm, self._t("BUBBLE up"))

    def _draw_event_delegation(self, c):
        self._box(c, 53 * mm, 52 * mm, 66 * mm, 13 * mm, "Stable #event-list listener", fill=PALE_BLUE, stroke=BLUE, size=6.0)
        xs = [10, 64, 118]
        for i, x in enumerate(xs, 1):
            self._box(c, x * mm, 22 * mm, 44 * mm, 15 * mm, f"Card {i}: Save button", fill=PALE_TEAL, stroke=TEAL, size=5.4)
            self._arrow(c, (x + 22) * mm, 37 * mm, 86 * mm, 52 * mm, color=TEAL)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.2); c.drawCentredString(self.width / 2, 14 * mm, self._t("closest() identifies the matching control after the click bubbles"))

    def _draw_form_submit_validation(self, c):
        xs, ws = self._horizontal_layout([30, 34, 36, 36], left_mm=7, right_mm=7)
        labels = ["Named controls", "Native constraints", "JS enhancement", "Server validation"]
        for i, (x, w, label) in enumerate(zip(xs, ws, labels)):
            self._box(c, x, 42 * mm, w, 17 * mm, label, fill=[PALE_BLUE, PALE_GOLD, PALE_TEAL, PALE_BLUE][i], stroke=[BLUE, HexColor("#B06A2F"), TEAL, NAVY][i], size=5.2)
            if i < 3: self._arrow(c, x + w, 50.5 * mm, xs[i + 1], 50.5 * mm)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.5); c.drawCentredString(self.width / 2, 29 * mm, self._t("Helpful client feedback"))
        c.setFillColor(MUTED); c.setFont("BookSans", 5.1); c.drawCentredString(self.width / 2, 18 * mm, self._t("The server still enforces authorization, data rules, and business rules"))

    def _draw_dom_read_decide_write(self, c):
        xs, ws = self._horizontal_layout([42, 42, 42], left_mm=9, right_mm=9)
        labels = [
            ("READ", "geometry and current state", PALE_BLUE, BLUE),
            ("DECIDE", "ordinary JavaScript data", PALE_GOLD, HexColor("#B06A2F")),
            ("WRITE", "classes, text, and nodes", PALE_TEAL, TEAL),
        ]
        for index, ((title, detail, fill, stroke), x, width) in enumerate(zip(labels, xs, ws)):
            self._box(c, x, 38 * mm, width, 16 * mm, title, fill=fill, stroke=stroke, size=6.4)
            c.setFillColor(MUTED); c.setFont("BookSans", 4.9)
            c.drawCentredString(x + width / 2, 31 * mm, self._t(detail))
            if index < 2:
                self._arrow(c, x + width, 46 * mm, xs[index + 1], 46 * mm, color=stroke)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.6)
        c.drawCentredString(self.width / 2, 17 * mm, self._t("Measure first; optimize only an observed interaction cost"))

    def _draw_mutation_observer_batch(self, c):
        self._box(c, 8 * mm, 47 * mm, 40 * mm, 14 * mm, "User event", fill=PALE_BLUE, stroke=BLUE, size=6.0)
        self._box(c, 66 * mm, 47 * mm, 40 * mm, 14 * mm, "State + render", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.8)
        self._box(c, 124 * mm, 47 * mm, 40 * mm, 14 * mm, "DOM changes", fill=PALE_TEAL, stroke=TEAL, size=5.8)
        self._arrow(c, 48 * mm, 54 * mm, 66 * mm, 54 * mm, color=BLUE)
        self._arrow(c, 106 * mm, 54 * mm, 124 * mm, 54 * mm, color=HexColor("#B06A2F"))
        record_xs = [27, 67, 107]
        for index, x in enumerate(record_xs, 1):
            self._box(c, x * mm, 22 * mm, 31 * mm, 10 * mm, f"Record {index}", fill=WHITE, stroke=TEAL, size=5.3)
            self._arrow(c, 144 * mm, 47 * mm, (x + 15.5) * mm, 32 * mm, color=TEAL)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.5)
        c.drawCentredString(self.width / 2, 14 * mm, self._t("One later callback receives the queued record batch"))

    def _draw_shadow_dom_boundary(self, c):
        c.setStrokeColor(BLUE); c.setLineWidth(0.9)
        c.roundRect(55 * mm, 15 * mm, 108 * mm, 53 * mm, 3 * mm, fill=0, stroke=1)
        c.setFillColor(BLUE); c.setFont("BookSans-Bold", 5.8)
        c.drawString(59 * mm, 62 * mm, self._t("SHADOW HOST"))
        self._box(c, 8 * mm, 40 * mm, 38 * mm, 16 * mm, "Light DOM child", fill=PALE_BLUE, stroke=BLUE, size=5.6)
        self._box(c, 68 * mm, 42 * mm, 38 * mm, 14 * mm, "<slot>", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.2)
        self._box(c, 118 * mm, 42 * mm, 35 * mm, 14 * mm, "Internal button", fill=PALE_TEAL, stroke=TEAL, size=5.2)
        self._box(c, 68 * mm, 21 * mm, 85 * mm, 11 * mm, "Shadow tree styles + structure", fill=WHITE, stroke=NAVY, size=5.4)
        self._arrow(c, 46 * mm, 48 * mm, 68 * mm, 49 * mm, color=HexColor("#B06A2F"))
        self._arrow(c, 135 * mm, 56 * mm, 39 * mm, 68 * mm, color=TEAL)
        c.setFillColor(TEAL); c.setFont("BookSans-Bold", 5.0)
        c.drawCentredString(91 * mm, 73 * mm, self._t("composed event crosses; target may be retargeted"))

    def _draw_dom_focus_restoration(self, c):
        if self.language == "tr":
            top = ["Odaktaki düğme", "Etkinlik kimliğini al", "Kartları yenile"]
            branches = ["Eylem duruyor", "Eylem görünümden çıktı"]
            outcomes = ["Yeni düğmeye odaklan", "Görünür bir denetime odaklan"]
        else:
            top = ["Focused button", "Remember event ID", "Replace cards"]
            branches = ["Action remains", "Action disappeared"]
            outcomes = ["Focus the new button", "Focus a stable control"]

        xs, widths = self._horizontal_layout([39, 43, 43], left_mm=9, right_mm=9)
        for i, (x, width, label) in enumerate(zip(xs, widths, top)):
            self._box(c, x, 54 * mm, width, 13 * mm, label, size=8)
            if i:
                self._arrow(c, xs[i - 1] + widths[i - 1], 60.5 * mm, x, 60.5 * mm)

        outcome_xs, outcome_widths = self._horizontal_layout([60, 60], left_mm=14, right_mm=14)
        start = xs[-1] + widths[-1] / 2
        fork_y = 41 * mm
        c.setStrokeColor(TEAL)
        c.setLineWidth(1.1)
        c.line(start, 54 * mm, start, fork_y)
        for x, width, branch, outcome in zip(outcome_xs, outcome_widths, branches, outcomes):
            center = x + width / 2
            c.line(start, fork_y, center, fork_y)
            self._arrow(c, center, fork_y, center, 27 * mm)
            self._box(c, x, 13 * mm, width, 14 * mm, outcome, fill=PALE_TEAL, stroke=TEAL, size=8)
            branch_width = pdfmetrics.stringWidth(branch, "BookSans", 7)
            c.setFillColor(HexColor("#F8FBFC"))
            c.rect(center - branch_width / 2 - mm, 31 * mm, branch_width + 2 * mm, 4.5 * mm, stroke=0, fill=1)
            c.setFillColor(INK)
            c.setFont("BookSans", 7)
            c.drawCentredString(center, 32.4 * mm, branch)

    def _draw_form_reset_order(self, c):
        if self.language == "tr":
            top = ("form.reset() çağrısı", "reset olayı · eski değerler", "Varsayılanları geri yükle")
            bottom = ("preventDefault() · değerler kalır", "Çağrı biter · oku ve çiz")
            proceed = "İptal yok"
        else:
            top = ("Call form.reset()", "reset event · edited values", "Restore control defaults")
            bottom = ("preventDefault() · keep edits", "Call returns · read and render")
            proceed = "Proceeds"

        xs, widths = self._horizontal_layout([37, 43, 43], left_mm=7, right_mm=7)
        for i, (x, width, label) in enumerate(zip(xs, widths, top)):
            self._box(c, x, 41 * mm, width, 13 * mm, label, size=7.4)
            if i:
                self._arrow(c, xs[i - 1] + widths[i - 1], 47.5 * mm, x, 47.5 * mm)
        gap_center = (xs[1] + widths[1] + xs[2]) / 2
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6)
        c.drawCentredString(gap_center, 56 * mm, proceed)

        accents = ((PALE_GOLD, HexColor("#B06A2F")), (PALE_TEAL, TEAL))
        for i, (label, (fill, stroke)) in enumerate(zip(bottom, accents), start=1):
            center = xs[i] + widths[i] / 2
            self._arrow(c, center, 41 * mm, center, 24 * mm, color=stroke)
            self._box(c, center - 26 * mm, 10 * mm, 52 * mm, 14 * mm,
                      label, fill=fill, stroke=stroke, size=7.3)

    def _draw_two_tab_storage_flow(self, c):
        if self.language == "tr":
            steps = ("B, [] kopyasını alır", "A, Robotics'i kaydeder", "B, kopyaya Web'i ekler")
            overwrite = "Değer değişir"
        else:
            steps = ("B captures []", "A saves Robotics", "B adds Web to snapshot")
            overwrite = "Replaces"
        xs, widths = self._horizontal_layout([42, 43, 43], left_mm=7, right_mm=7)
        for i, (x, width, label) in enumerate(zip(xs, widths, steps)):
            self._box(c, x, 40 * mm, width, 13 * mm, label, size=7.6)
            if i:
                self._arrow(c, xs[i - 1] + widths[i - 1], 46.5 * mm, x, 46.5 * mm)
        outcomes = (('["robotics"]', PALE_TEAL, TEAL), ('["web"]', PALE_GOLD, HexColor("#B06A2F")))
        for i, (label, fill, stroke) in enumerate(outcomes, start=1):
            center = xs[i] + widths[i] / 2
            self._arrow(c, center, 40 * mm, center, 24 * mm, color=stroke)
            self._box(c, xs[i], 11 * mm, widths[i], 13 * mm, label, fill=fill, stroke=stroke, size=8)
        self._arrow(c, xs[1] + widths[1], 17.5 * mm, xs[2], 17.5 * mm, color=NAVY)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6)
        c.drawCentredString((xs[1] + widths[1] + xs[2]) / 2, 26 * mm, overwrite)

    def _draw_retry_workshop_gate(self, c):
        if self.language == "tr":
            questions = ("Durum 429 veya 503 mü?", "Deneme hakkı kaldı mı?", "Bekleme bütçeye sığıyor mu?")
            stops = ("Durumu bildir", "Deneme sınırını bildir", "Süre sınırını bildir")
            yes, no = "Evet", "Hayır"
            proceed = "Üçü de evetse sinyalle bekle ve sonraki GET'ten önce süreyi denetle."
        else:
            questions = ("Is it 429 or 503?", "Is a retry available?", "Does the delay fit?")
            stops = ("Report the status", "Report the attempt limit", "Report the time budget")
            yes, no = "Yes", "No"
            proceed = "Three yes answers allow an abortable wait and a deadline check before the next GET."

        xs, widths = self._horizontal_layout([44, 44, 46], left_mm=7, right_mm=7)
        accent = HexColor("#B06A2F")
        for i, (x, width, question, stop) in enumerate(zip(xs, widths, questions, stops)):
            center = x + width / 2
            self._box(c, x, 49 * mm, width, 13 * mm, question, size=7.4)
            self._box(c, x, 22 * mm, width, 12 * mm, stop, fill=PALE_GOLD, stroke=accent, size=7.4)
            self._arrow(c, center, 49 * mm, center, 34 * mm, color=accent)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 6.5)
            c.drawString(center + 3 * mm, 40 * mm, no)
            if i:
                prev = xs[i - 1] + widths[i - 1]
                self._arrow(c, prev, 55.5 * mm, x, 55.5 * mm)
                c.setFillColor(MUTED)
                c.drawCentredString((prev + x) / 2, 63.5 * mm, yes)
        self._box(c, 7 * mm, 11 * mm, self.width - 14 * mm, 8 * mm,
                  proceed, fill=PALE_TEAL, stroke=TEAL, size=7.6)

    def _draw_response_ownership_order(self, c):
        if self.language == "tr":
            a_start, a_end = "A başlar", "A geç biter"
            b_start, b_end = "B başlar", "B'nin sonucu yazılır"
            note = "B başladıktan sonra görünüm B'ye aittir. İşlem izi A'nın tamamlandığını gösterir."
            time = "Zaman"
        else:
            a_start, a_end = "A starts", "A finishes late"
            b_start, b_end = "B starts", "Publish B's result"
            note = "B owns the view after it starts. The trace still records A's completion."
            time = "Time"

        right = self.width / mm
        nodes = [
            (a_start, 11, 49, 32, PALE_BLUE, BLUE),
            (a_end, right - 43, 49, 35, PALE_BLUE, BLUE),
            (b_start, 49, 27, 31, PALE_TEAL, TEAL),
            (b_end, 89, 27, 37, PALE_TEAL, TEAL),
        ]
        for label, x, y, width, fill, stroke in nodes:
            self._box(c, x * mm, y * mm, width * mm, 12 * mm, label, fill=fill, stroke=stroke, size=7.6)
        self._arrow(c, 43 * mm, 55 * mm, (right - 43) * mm, 55 * mm, color=BLUE)
        self._arrow(c, 80 * mm, 33 * mm, 89 * mm, 33 * mm, color=TEAL)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 7)
        c.drawCentredString(self.width / 2, 64 * mm, time)
        self._box(c, 9 * mm, 11 * mm, self.width - 18 * mm, 10 * mm, note,
                  fill=WHITE, stroke=BLUE, size=7.5)

    def _draw_ndjson_record_boundaries(self, c):
        if self.language == "tr":
            top_title = "Birinci parça · ikinci kayıt henüz tamamlanmadı"
            top = ("… G + C3", "Çözücü C3'ü tutar", "Tampon G'de biter", "İkinci kayıt bekler")
            bottom_title = "İkinci parça · karakter ve satır tamamlanır"
            bottom = ("B6 … + LF", "Çözücü ö üretir", "LF satırı bitirir", "Göl Atölyesi görünür")
        else:
            top_title = "First delivery · the second record is incomplete"
            top = ("… G + C3", "Decoder holds C3", "Buffer ends at G", "Second row waits")
            bottom_title = "Second delivery · the character and line finish"
            bottom = ("B6 … + LF", "Decoder emits ö", "LF ends the line", "Show Göl Atölyesi")

        xs, widths = self._horizontal_layout([31, 35, 34, 34], left_mm=7, right_mm=7)
        for title, values, y, fill, stroke in (
            (top_title, top, 47, PALE_BLUE, BLUE),
            (bottom_title, bottom, 20, PALE_TEAL, TEAL),
        ):
            c.setFillColor(MUTED)
            c.setFont("BookSans-Bold", 7.4)
            c.drawString(xs[0], (y + 17) * mm, title)
            for i, (x, width, value) in enumerate(zip(xs, widths, values)):
                self._box(c, x, y * mm, width, 12 * mm, value, fill=fill, stroke=stroke, size=7.2)
                if i:
                    self._arrow(c, xs[i - 1] + widths[i - 1], (y + 6) * mm, x, (y + 6) * mm, color=stroke)

    def _draw_concurrency_admission(self, c):
        if self.language == "tr":
            titles = ("İlk iki istek başladıktan sonra", "B sonuçlanıp C başladıktan sonra")
            rows = (
                ("Kuyrukta · C, D", "Etkin · A, B", "Sonuçlanan · —"),
                ("Kuyrukta · D", "Etkin · A, C", "Sonuçlanan · B"),
            )
        else:
            titles = ("After the first two requests start", "After B settles and C starts")
            rows = (
                ("Queued · C, D", "Active · A, B", "Settled · —"),
                ("Queued · D", "Active · A, C", "Settled · B"),
            )

        xs, widths = self._horizontal_layout([43, 43, 43], left_mm=9, right_mm=9)
        styles = ((PALE_GOLD, HexColor("#B06A2F")), (PALE_BLUE, BLUE), (PALE_TEAL, TEAL))
        for title, row, y in zip(titles, rows, (47, 21)):
            c.setFillColor(MUTED)
            c.setFont("BookSans-Bold", 7.4)
            c.drawString(xs[0], (y + 16) * mm, title)
            for i, (x, width, label, (fill, stroke)) in enumerate(zip(xs, widths, row, styles)):
                self._box(c, x, y * mm, width, 12 * mm, label, fill=fill, stroke=stroke, size=8)
                if i:
                    self._arrow(c, xs[i - 1] + widths[i - 1], (y + 6) * mm, x, (y + 6) * mm, color=stroke)

    def _draw_pagination_demand(self, c):
        if self.language == "tr":
            heading = "Üç etkinliklik önizlemede istek sırası"
            stages = ("GET · ilk sayfa", "GET · cursor=m2%2FX%2B", "break · yineleyici kapanır")
            outcomes = ("İki etkinlik gösterilir", "Bir etkinlik gösterilir", "Toplam iki istek")
        else:
            heading = "Requests made by the three-event preview"
            stages = ("GET · first page", "GET · cursor=m2%2FX%2B", "break · close iterator")
            outcomes = ("Show two events", "Show one event", "Two requests total")

        xs, widths = self._horizontal_layout([42, 46, 42], left_mm=8, right_mm=8)
        c.setFillColor(MUTED)
        c.setFont("BookSans-Bold", 7.4)
        c.drawString(xs[0], 64 * mm, heading)
        for i, (x, width, stage, outcome) in enumerate(zip(xs, widths, stages, outcomes)):
            self._box(c, x, 45 * mm, width, 13 * mm, stage, size=7.6)
            if i:
                self._arrow(c, xs[i - 1] + widths[i - 1], 51.5 * mm, x, 51.5 * mm)
            center = x + width / 2
            self._arrow(c, center, 45 * mm, center, 31 * mm, color=TEAL)
            self._box(c, x, 18 * mm, width, 13 * mm, outcome,
                      fill=PALE_TEAL, stroke=TEAL, size=7.6)

    def _draw_http_cache_workshop(self, c):
        if self.language == "tr":
            headings = ("Tarayıcı kararı", "Ağda ne olur?", "Fetch'in verdiği yanıt")
            rows = (
                ("Taze kopyayı kullan", "Sunucuya istek gitmez", "200 · saklanan gövde"),
                ("Saklanan etiketi gönder", "304 · etiket eşleşir", "200 · saklanan gövde"),
                ("Saklanan etiketi gönder", "200 · etiket değişmiş", "200 · yeni gövde"),
            )
        else:
            headings = ("Browser decision", "Network exchange", "Response from Fetch")
            rows = (
                ("Reuse fresh copy", "No request to server", "200 · stored body"),
                ("Send saved tag", "304 · tag matches", "200 · stored body"),
                ("Send saved tag", "200 · tag changed", "200 · new body"),
            )
        xs, widths = self._horizontal_layout([43, 49, 43], left_mm=7, right_mm=7)
        c.setFillColor(MUTED)
        c.setFont("BookSans-Bold", 8)
        for x, width, heading in zip(xs, widths, headings):
            c.drawCentredString(x + width / 2, 69 * mm, heading)
        fills = (PALE_BLUE, PALE_GOLD, PALE_TEAL)
        strokes = (BLUE, HexColor("#B06A2F"), TEAL)
        for base, row in zip((51, 32, 13), rows):
            for i, (x, width, label) in enumerate(zip(xs, widths, row)):
                self._box(c, x, base * mm, width, 13 * mm, label,
                          fill=fills[i], stroke=strokes[i], size=8)
                if i:
                    middle = (base + 6.5) * mm
                    self._arrow(c, xs[i - 1] + widths[i - 1], middle, x, middle)

    def _draw_timing_workshop(self, c):
        if self.language == "tr":
            time_label, probe_label, ready_label = "Deneme başından geçen süre", "Zamanlayıcı", "Sonuç hazır"
            rows = ("Ağ yanıtını bekleme", "Tek uzun görev", "Kısa görevler")
            waiting, blocking = "Sunucu yanıtı bekleniyor", "Ana iş parçacığı meşgul"
        else:
            time_label, probe_label, ready_label = "Time from the start of the trial", "Probe", "Result ready"
            rows = ("Network wait", "One long task", "Work in slices")
            waiting, blocking = "Awaiting server response", "Main thread occupied"

        start, end = 54 * mm, self.width - 9 * mm
        span = end - start
        ready = start + span * .83
        stride = (ready - start) / 7
        probes = (start + .22 * span, start + .93 * span, start + 2 * stride - mm)
        c.setFillColor(MUTED)
        c.setFont("BookSans-Bold", 8)
        c.drawString(start, 83 * mm, time_label)
        self._arrow(c, start, 79 * mm, end, 79 * mm, color=NAVY)
        for i, (y, title, probe) in enumerate(zip((65 * mm, 44 * mm, 23 * mm), rows, probes)):
            c.setFillColor(INK)
            c.setFont("BookSans-Bold", 8.1)
            c.drawString(8 * mm, y - 2.6, title)
            c.setStrokeColor(NAVY)
            c.setLineWidth(.6)
            c.line(start, y, end, y)
            if i == 0:
                self._box(c, start, y - 4 * mm, ready - start, 8 * mm, waiting,
                          fill=PALE_BLUE, stroke=BLUE, size=7.4)
            elif i == 1:
                self._box(c, start, y - 4 * mm, ready - start, 8 * mm, blocking,
                          fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=7.4)
            else:
                for j in range(7):
                    self._box(c, start + j * stride, y - 4 * mm, stride - 2 * mm, 8 * mm, "",
                              fill=PALE_TEAL, stroke=TEAL)
            c.setFillColor(NAVY)
            c.circle(ready, y, 1.3 * mm, stroke=0, fill=1)
            c.setStrokeColor(TEAL)
            c.setLineWidth(1.2)
            c.line(probe, y + 4.5 * mm, probe, y + 7 * mm)
            c.setFillColor(TEAL)
            c.setFont("BookSans-Bold", 7.4)
            c.drawCentredString(probe, y + 8 * mm, probe_label)
        c.setFillColor(NAVY)
        c.circle(start, 12 * mm, 1.3 * mm, stroke=0, fill=1)
        c.setFont("BookSans", 7.4)
        c.drawString(start + 3 * mm, 12 * mm - 2.4, ready_label)

    def _draw_panel_order(self, c):
        if self.language == "tr":
            headings = ("Deneme başlar", "İlk sonuç", "İkinci sonuç")
            trials = (
                ("Etkinlik önce gelir", (
                    ("İki girdi bekliyor", "Duyuru gizli"),
                    ("Etkinlik geldi", "Etkinlik görünür"),
                    ("Duyuru reddedildi", "Etkinlik görünür kalır"),
                )),
                ("Duyuru önce gelir", (
                    ("İki girdi bekliyor", "Duyuru gizli"),
                    ("Duyuru geldi", "Duyuru hâlâ gizli"),
                    ("Etkinlik geldi", "İki bilgi de görünür"),
                )),
            )
        else:
            headings = ("Trial begins", "First completion", "Second completion")
            trials = (
                ("Event arrives first", (
                    ("Both inputs pending", "Notice hidden"),
                    ("Event arrives", "Event appears"),
                    ("Notice rejects", "Event stays visible"),
                )),
                ("Notice arrives first", (
                    ("Both inputs pending", "Notice hidden"),
                    ("Notice arrives", "Notice stays hidden"),
                    ("Event arrives", "Both appear"),
                )),
            )
        xs, widths = self._horizontal_layout([43, 47, 43], left_mm=8, right_mm=8)
        c.setFillColor(MUTED)
        c.setFont("BookSans-Bold", 8)
        for x, w, heading in zip(xs, widths, headings):
            c.drawCentredString(x + w / 2, 79 * mm, heading)
        fills = (PALE_BLUE, PALE_GOLD, PALE_TEAL)
        strokes = (BLUE, HexColor("#B06A2F"), TEAL)
        for (trial, stages), base in zip(trials, (52, 21)):
            c.setFillColor(INK)
            c.setFont("BookSans-Bold", 8.2)
            c.drawString(xs[0], (base + 16) * mm, trial)
            for index, (x, w, (stage, visible)) in enumerate(zip(xs, widths, stages)):
                self._box(c, x, base * mm, w, 12 * mm, stage,
                          fill=fills[index], stroke=strokes[index], size=8)
                if index:
                    middle = (base + 6) * mm
                    self._arrow(c, xs[index - 1] + widths[index - 1], middle, x, middle)
                c.setFillColor(MUTED)
                c.setFont("BookSans", 7.8)
                c.drawCentredString(x + w / 2, (base - 4.5) * mm, visible)

    def _draw_clinic_response_paths(self, c):
        if self.language == "tr":
            routes = (
                ("Yönlendirmeli yanıt", (
                    ("Etkinlik isteği", "GET /api/clinic-events"),
                    ("302 · Location başlığı", "/clinic-sign-in"),
                    ("200 · HTML", "Son yol: /clinic-sign-in"),
                )),
                ("İlk adreste yanıt", (
                    ("Etkinlik isteği", "GET /api/clinic-events"),
                    ("200 · HTML", "Sayfa işleyicisinin yanıtı"),
                    ("Yönlendirme yok", "Son yol: /api/clinic-events"),
                )),
            )
        else:
            routes = (
                ("Redirected response", (
                    ("Event request", "GET /api/clinic-events"),
                    ("302 · Location header", "/clinic-sign-in"),
                    ("200 · HTML", "Final path: /clinic-sign-in"),
                )),
                ("Response at the original address", (
                    ("Event request", "GET /api/clinic-events"),
                    ("200 · HTML", "Page handler responds"),
                    ("No redirect", "Final path: /api/clinic-events"),
                )),
            )
        xs, widths = self._horizontal_layout([43, 47, 44], left_mm=8, right_mm=8)
        fills = (PALE_BLUE, PALE_GOLD, PALE_TEAL)
        strokes = (BLUE, HexColor("#B06A2F"), TEAL)
        for (route, stages), base in zip(routes, (48, 18)):
            c.setFillColor(INK)
            c.setFont("BookSans-Bold", 8.6)
            c.drawString(xs[0], (base + 18) * mm, route)
            for i, (x, w, (stage, detail)) in enumerate(zip(xs, widths, stages)):
                self._box(c, x, base * mm, w, 12 * mm, stage,
                          fill=fills[i], stroke=strokes[i], size=8.1)
                if i:
                    center = (base + 6) * mm
                    self._arrow(c, xs[i - 1] + widths[i - 1], center, x, center)
                c.setFillColor(MUTED)
                c.setFont("BookSans", 7.5)
                c.drawCentredString(x + w / 2, (base - 4.5) * mm, detail)

    def _draw_native_module_phases(self, c):
        if self.language == "tr":
            heading = "Bir modülü tarayıcıda içe aktarma"
            stages = ("Kaynağı getir", "Kodu çözümle", "Adları bağla", "Modülü değerlendir")
            evidence = (
                ("Ağ durumu", "ve medya türü"),
                ("JavaScript", "sözdizimi"),
                ("İstenen ad", "ve dışa aktarma"),
                ("Üst düzey kod", "ve sonuç"),
            )
        else:
            heading = "Importing a module in the browser"
            stages = ("Fetch the source", "Parse the code", "Link the names", "Evaluate the module")
            evidence = (
                ("Network status", "and media type"),
                ("JavaScript", "syntax"),
                ("Requested name", "and export"),
                ("Top-level code", "and result"),
            )
        xs, widths = self._horizontal_layout([35, 35, 35, 35], left_mm=7, right_mm=7)
        c.setFillColor(INK)
        c.setFont("BookSans-Bold", 8.5)
        c.drawString(xs[0], 57 * mm, heading)
        for i, (x, w, stage, detail) in enumerate(zip(xs, widths, stages, evidence)):
            final = i == len(stages) - 1
            self._box(c, x, 32 * mm, w, 15 * mm, stage,
                      fill=PALE_TEAL if final else PALE_BLUE,
                      stroke=TEAL if final else BLUE, size=7.6)
            if i:
                self._arrow(c, xs[i - 1] + widths[i - 1], 39.5 * mm, x, 39.5 * mm)
            c.setFillColor(MUTED)
            c.setFont("BookSans", 7.8)
            for y, label in zip((24, 19), detail):
                c.drawCentredString(x + w / 2, y * mm, label)

    def _draw_checked_js_paths(self, c):
        if self.language == "tr":
            paths = (
                ("Kaynak kod denetimi", (
                    ("JavaScript ve JSDoc", "Çağrı ve tür açıklaması"),
                    ("TypeScript denetimi", "Alanların türlerini karşılaştır"),
                    ("Denetim sonucu", "Örneğin TS2322"),
                )),
                ("Tarayıcıda çalışma", (
                    ("JSON verisini oku", "İlk tür: unknown"),
                    ("Alanları doğrula", "Sayı türlerini denetle"),
                    ("Kapasite kuralı", "Sonucu hesapla veya hatayı göster"),
                )),
            )
        else:
            paths = (
                ("Check the source", (
                    ("JavaScript and JSDoc", "Call and type description"),
                    ("TypeScript check", "Compare field types"),
                    ("Checking result", "For example, TS2322"),
                )),
                ("Run in the browser", (
                    ("Read the JSON value", "Initial type: unknown"),
                    ("Validate fields", "Check for numeric values"),
                    ("Apply the capacity rule", "Calculate or show an error"),
                )),
            )
        xs, widths = self._horizontal_layout([43, 47, 44], left_mm=8, right_mm=8)
        for (heading, stages), base in zip(paths, (50, 20)):
            c.setFillColor(INK)
            c.setFont("BookSans-Bold", 8.4)
            c.drawString(xs[0], (base + 18) * mm, heading)
            for i, (x, width, (stage, detail)) in enumerate(zip(xs, widths, stages)):
                fill, stroke = (PALE_TEAL, TEAL) if i == 2 else (PALE_BLUE, BLUE)
                self._box(c, x, base * mm, width, 12 * mm, stage,
                          fill=fill, stroke=stroke, size=8.1)
                if i:
                    center = (base + 6) * mm
                    self._arrow(c, xs[i - 1] + widths[i - 1], center, x, center)
                c.setFillColor(MUTED)
                c.setFont("BookSans", 7.5)
                c.drawCentredString(x + width / 2, (base - 4.5) * mm, detail)

    def _draw_deployment_base(self, c):
        if self.language == "tr":
            title = "Belge yolu her iki denemede de /campus/"
            rows = [
                ("base = /", "/assets/main-….js", "404 · betik bulunamadı"),
                ("base = /campus/", "/campus/assets/main-….js", "200 · betik yüklendi"),
            ]
            labels = ("Derleme ayarı", "Tarayıcının istediği betik", "Sunucunun yanıtı")
        else:
            title = "Document path in both trials is /campus/"
            rows = [
                ("base = /", "/assets/main-….js", "404 · script missing"),
                ("base = /campus/", "/campus/assets/main-….js", "200 · script loaded"),
            ]
            labels = ("Build setting", "Browser's script request", "Server response")
        xs, widths = self._horizontal_layout([40, 51, 43], left_mm=8, right_mm=8)
        c.setFillColor(INK)
        c.setFont("BookSans-Bold", 8.6)
        c.drawString(xs[0], 69 * mm, title)
        c.setFont("BookSans", 7.6)
        for x, width, label in zip(xs, widths, labels):
            c.drawCentredString(x + width / 2, 59 * mm, label)
        for position, row in enumerate(rows):
            y = (39 - 22 * position) * mm
            for i, (x, width, stage) in enumerate(zip(xs, widths, row)):
                palette = (PALE_BLUE, BLUE)
                if i == 2:
                    palette = (PALE_GOLD, HexColor("#B06A2F")) if position == 0 else (PALE_TEAL, TEAL)
                self._box(c, x, y, width, 13 * mm, stage,
                          size=8, fill=palette[0], stroke=palette[1])
                if i:
                    center = y + 6.5 * mm
                    self._arrow(c, xs[i - 1] + widths[i - 1], center, x, center)

    def _draw_server_request_flow(self, c):
        tr = self.language == "tr"
        steps = ("Tarayıcı", "Ortam türü", "JSON ayrıştırma", "Alan doğrulama", "Diziye ekleme") if tr else (
            "Browser", "Media type", "Parse JSON", "Validate fields", "Store in array",
        )
        details = ("İstemci", "Express sunucusu · POST /api/events") if tr else (
            "Client", "Express server · POST /api/events",
        )
        responses = ("415 · Biçim", "400 · Sözdizimi", "422 · Alan", "201 · Location") if tr else (
            "415 · Media", "400 · Syntax", "422 · Field", "201 · Location",
        )
        xs, widths = self._horizontal_layout([24, 27, 31, 31, 29], left_mm=5, right_mm=5)
        c.setFont("BookSans-Bold", 8.5)
        c.setFillColor(INK)
        c.drawString(xs[0], 74 * mm, details[0])
        c.drawString(xs[1], 74 * mm, details[1])
        for index, (x, width, label) in enumerate(zip(xs, widths, steps)):
            self._box(c, x, 47 * mm, width, 17 * mm, label, size=7.4,
                      fill=PALE_TEAL if index == 4 else PALE_BLUE,
                      stroke=TEAL if index == 4 else BLUE)
            if index:
                self._arrow(c, xs[index - 1] + widths[index - 1], 55.5 * mm, x, 55.5 * mm)
                color = TEAL if index == 4 else HexColor("#A55424")
                center = x + width / 2
                self._arrow(c, center, 47 * mm, center, 32 * mm, color=color)
                self._box(c, x, 18 * mm, width, 14 * mm, responses[index - 1], size=7.4,
                          fill=PALE_TEAL if index == 4 else PALE_GOLD, stroke=color)
        c.setFont("BookSans", 7.5)
        c.setFillColor(MUTED)
        c.drawCentredString(self.width / 2, 12 * mm,
                            "İlk hata yanıtı akışı sonlandırır." if tr else "The first rejection ends the exchange.")

    def _draw_async_event_loop(self, c):
        self._box(c, 62 * mm, 52 * mm, 50 * mm, 14 * mm, "Call stack", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.5)
        self._box(c, 8 * mm, 25 * mm, 48 * mm, 16 * mm, "Browser facilities", fill=PALE_BLUE, stroke=BLUE, size=6.0)
        self._box(c, 65 * mm, 25 * mm, 44 * mm, 16 * mm, "Microtasks", fill=PALE_TEAL, stroke=TEAL, size=6.0)
        self._box(c, 118 * mm, 25 * mm, 44 * mm, 16 * mm, "Tasks", fill=WHITE, stroke=NAVY, size=6.0)
        self._arrow(c, 32 * mm, 41 * mm, 71 * mm, 52 * mm, color=BLUE)
        self._arrow(c, 87 * mm, 41 * mm, 87 * mm, 52 * mm, color=TEAL)
        self._arrow(c, 140 * mm, 41 * mm, 107 * mm, 52 * mm, color=NAVY)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.3)
        c.drawCentredString(self.width / 2, 16 * mm, self._t("render opportunity"))

    def _draw_promise_states(self, c):
        self._box(c, 10 * mm, 39 * mm, 39 * mm, 15 * mm, "pending", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=6.4)
        self._box(c, 122 * mm, 50 * mm, 40 * mm, 14 * mm, "fulfilled", fill=PALE_TEAL, stroke=TEAL, size=6.2)
        self._box(c, 122 * mm, 25 * mm, 40 * mm, 14 * mm, "rejected", fill=WHITE, stroke=HexColor("#B85C4A"), size=6.2)
        self._box(c, 61 * mm, 39 * mm, 46 * mm, 15 * mm, "adopts another promise", fill=PALE_BLUE, stroke=BLUE, size=5.3)
        self._arrow(c, 49 * mm, 46.5 * mm, 61 * mm, 46.5 * mm)
        self._arrow(c, 49 * mm, 50 * mm, 122 * mm, 57 * mm, color=TEAL)
        self._arrow(c, 49 * mm, 43 * mm, 122 * mm, 32 * mm, color=HexColor("#B85C4A"))
        self._arrow(c, 107 * mm, 49 * mm, 122 * mm, 57 * mm, color=TEAL)
        self._arrow(c, 107 * mm, 43 * mm, 122 * mm, 32 * mm, color=HexColor("#B85C4A"))

    def _draw_async_await_suspension(self, c):
        xs, ws = self._horizontal_layout([32, 34, 42, 38], left_mm=4, right_mm=4)
        labels = ["Caller continues", "Async function", "await pending promise", "Resume as microtask"]
        for i, (x, w, label) in enumerate(zip(xs, ws, labels)):
            self._box(c, x, 37 * mm, w, 18 * mm, label, fill=[PALE_BLUE, PALE_GOLD, WHITE, PALE_TEAL][i], stroke=[BLUE, HexColor("#B06A2F"), NAVY, TEAL][i], size=5.2)
            if i < 3: self._arrow(c, x + w, 46 * mm, xs[i + 1], 46 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.2)
        c.drawCentredString(self.width / 2, 22 * mm, "await does not block the browser event loop" if self.language == "en" else "await tarayıcı olay döngüsünü engellemez")

    def _draw_fetch_pipeline(self, c):
        labels = ["Request", "Response", "Decode body", "Validate data", "UI state", "Render"]
        xs, ws = self._horizontal_layout([23, 24, 27, 27, 23, 22], left_mm=4, right_mm=4)
        for i, (x, w, label) in enumerate(zip(xs, ws, labels)):
            self._box(c, x, 39 * mm, w, 17 * mm, label, fill=PALE_TEAL if i == 5 else (PALE_GOLD if i in (2, 3) else PALE_BLUE), stroke=TEAL if i == 5 else (HexColor("#B06A2F") if i in (2, 3) else BLUE), size=4.9)
            if i < 5: self._arrow(c, x + w, 47.5 * mm, xs[i + 1], 47.5 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.1)
        c.drawCentredString(self.width / 2, 23 * mm, "Each boundary can succeed or fail independently" if self.language == "en" else "Her sınır bağımsız olarak başarılı olabilir veya hata verebilir")

    def _draw_async_failure_boundaries(self, c):
        labels = ["Transport", "HTTP status", "Representation", "Data contract", "Application"]
        xs, ws = self._horizontal_layout([28, 30, 30, 30, 28], left_mm=5, right_mm=5)
        for i, (x, w, label) in enumerate(zip(xs, ws, labels)):
            self._box(c, x, 45 * mm, w, 16 * mm, label, fill=PALE_BLUE if i % 2 == 0 else PALE_GOLD, stroke=BLUE if i % 2 == 0 else HexColor("#B06A2F"), size=5.0)
            c.setFillColor(MUTED); c.setFont("BookSans", 4.7)
            evidence = ["catch", "response.ok", "content-type", "validation", "state + message"][i]
            c.drawCentredString(x + w / 2, 35 * mm, evidence)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.4)
        c.drawCentredString(self.width / 2, 20 * mm, "Do not collapse every outcome into 'network error'" if self.language == "en" else "Her sonucu 'ağ hatası' adı altında birleştirmeyin")

    def _draw_async_cancellation_race(self, c):
        self._box(c, 8 * mm, 49 * mm, 37 * mm, 14 * mm, "Request 1", fill=WHITE, stroke=MUTED, size=6)
        self._box(c, 8 * mm, 25 * mm, 37 * mm, 14 * mm, "Request 2", fill=PALE_BLUE, stroke=BLUE, size=6)
        self._box(c, 67 * mm, 49 * mm, 38 * mm, 14 * mm, "abort old", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.8)
        self._box(c, 67 * mm, 25 * mm, 38 * mm, 14 * mm, "latest guard", fill=PALE_TEAL, stroke=TEAL, size=5.8)
        self._box(c, 125 * mm, 34 * mm, 39 * mm, 20 * mm, "Only current result renders", fill=PALE_TEAL, stroke=TEAL, size=5.0)
        self._arrow(c, 45 * mm, 56 * mm, 67 * mm, 56 * mm, color=HexColor("#B06A2F"))
        self._arrow(c, 45 * mm, 32 * mm, 67 * mm, 32 * mm, color=BLUE)
        self._arrow(c, 105 * mm, 32 * mm, 125 * mm, 42 * mm, color=TEAL)

    def _draw_cors_preflight(self, c):
        labels = ["Page origin", "OPTIONS preflight", "Server permission", "Actual request", "Readable response"]
        xs, ws = self._horizontal_layout([28, 32, 32, 29, 30], left_mm=4, right_mm=4)
        for i, (x, w, label) in enumerate(zip(xs, ws, labels)):
            self._box(c, x, 43 * mm, w, 18 * mm, label, fill=PALE_TEAL if i == 4 else (PALE_GOLD if i in (1, 2) else PALE_BLUE), stroke=TEAL if i == 4 else (HexColor("#B06A2F") if i in (1, 2) else BLUE), size=4.8)
            if i < 4: self._arrow(c, x + w, 52 * mm, xs[i + 1], 52 * mm)
        c.setFillColor(MUTED); c.setFont("BookSans", 5.1)
        c.drawCentredString(self.width / 2, 26 * mm, "The server grants permission; JavaScript cannot grant it to itself" if self.language == "en" else "İzni sunucu verir; JavaScript kendisine izin veremez")

    def _draw_browser_storage_scopes(self, c):
        labels = [("Memory", "this page lifetime"), ("sessionStorage", "tab session"), ("localStorage", "origin persistence"), ("IndexedDB", "large structured data")]
        xs, ws = self._horizontal_layout([37, 39, 39, 39], left_mm=5, right_mm=5)
        for i, ((title, detail), x, w) in enumerate(zip(labels, xs, ws)):
            self._box(c, x, 43 * mm, w, 17 * mm, title, fill=PALE_BLUE if i < 2 else PALE_TEAL, stroke=BLUE if i < 2 else TEAL, size=5.7)
            c.setFillColor(MUTED); c.setFont("BookSans", 4.8)
            c.drawCentredString(x + w / 2, 34 * mm, self._t(detail))
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.3)
        c.drawCentredString(self.width / 2, 20 * mm, "Storage is origin-scoped and is not a safe place for secrets" if self.language == "en" else "Depolama origin kapsamındadır ve sırlar için güvenli değildir")

    def _draw_fetch_body_lifecycle(self, c):
        self._box(c, 8 * mm, 42 * mm, 42 * mm, 17 * mm, "Response body stream", fill=PALE_BLUE, stroke=BLUE, size=5.3)
        self._box(c, 64 * mm, 42 * mm, 43 * mm, 17 * mm, "clone before reading", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.2)
        self._box(c, 122 * mm, 53 * mm, 41 * mm, 14 * mm, "Consumer A: json()", fill=PALE_TEAL, stroke=TEAL, size=5.3)
        self._box(c, 122 * mm, 27 * mm, 41 * mm, 14 * mm, "Consumer B: text()", fill=PALE_TEAL, stroke=TEAL, size=5.3)
        self._arrow(c, 50 * mm, 50.5 * mm, 64 * mm, 50.5 * mm, color=BLUE)
        self._arrow(c, 107 * mm, 53 * mm, 122 * mm, 60 * mm, color=TEAL)
        self._arrow(c, 107 * mm, 47 * mm, 122 * mm, 34 * mm, color=TEAL)
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.5)
        c.drawCentredString(self.width / 2, 18 * mm, self._t("bodyUsed = true"))

    def _draw_response_workshop_gate(self, c):
        en = self.language == "en"
        labels = (
            ("1  GET events", "2  HTTP 200 + headers", "3  Body read waits")
            if en else ("1  GET isteği", "2  HTTP 200 + başlıklar", "3  Gövde okuması bekler")
        )
        xs, widths = self._horizontal_layout([40, 48, 47], left_mm=7, right_mm=7)
        for i, (label, x, w) in enumerate(zip(labels, xs, widths)):
            self._box(c, x, 50 * mm, w, 16 * mm, label,
                      fill=PALE_GOLD if i == 2 else PALE_BLUE,
                      stroke=HexColor("#A66A33") if i == 2 else BLUE, size=7.0)
            if i:
                self._arrow(c, xs[i - 1] + widths[i - 1], 58 * mm, x, 58 * mm, color=BLUE)
        branches = (
            ("Release: decode and validate", "Cancel: body read rejects")
            if en else ("Tamamlat: çözümle ve doğrula", "İptal: gövde okuması reddedilir")
        )
        bx, bw = self._horizontal_layout([72, 71], left_mm=7, right_mm=7)
        branch_start = xs[-1] + widths[-1] / 2
        for i, label in enumerate(branches):
            edge = TEAL if i == 0 else HexColor("#A34E3D")
            self._box(c, bx[i], 19 * mm, bw[i], 16 * mm, label,
                      fill=PALE_TEAL if i == 0 else HexColor("#F8ECE8"), stroke=edge, size=7.0)
            self._arrow(c, branch_start, 50 * mm, bx[i] + bw[i] / 2, 35 * mm, color=edge)
        c.setFillColor(MUTED)
        c.setFont("BookSans", 6.4)
        c.drawCentredString(self.width / 2, 12 * mm,
                            "The status is known before the result is usable." if en
                            else "Sonuç kullanılabilir olmadan önce durum kodu bilinir.")

    def _draw_accessible_async_state(self, c):
        self._box(c, 7 * mm, 48 * mm, 31 * mm, 15 * mm, "Start request", fill=PALE_BLUE, stroke=BLUE, size=5.3)
        self._box(c, 52 * mm, 48 * mm, 34 * mm, 15 * mm, "busy + status", fill=PALE_GOLD, stroke=HexColor("#B06A2F"), size=5.3)
        outcomes = [("success", 101, 60, PALE_TEAL, TEAL), ("empty", 101, 41, WHITE, BLUE), ("error", 101, 22, WHITE, HexColor("#B85C4A"))]
        self._arrow(c, 38 * mm, 55.5 * mm, 52 * mm, 55.5 * mm, color=BLUE)
        for label, x, y, fill, stroke in outcomes:
            self._box(c, x * mm, y * mm, 31 * mm, 12 * mm, label, fill=fill, stroke=stroke, size=5.6)
            self._arrow(c, 86 * mm, 55.5 * mm, x * mm, (y + 6) * mm, color=stroke)
        self._box(c, 141 * mm, 39 * mm, 24 * mm, 19 * mm, "FOCUS", fill=PALE_BLUE, stroke=NAVY, size=5.2)
        for _, x, y, _, stroke in outcomes:
            self._arrow(c, (x + 31) * mm, (y + 6) * mm, 141 * mm, 48.5 * mm, color=stroke)
        c.setFillColor(MUTED); c.setFont("BookSans", 4.9)
        c.drawCentredString(self.width / 2, 14 * mm, "aria-busy becomes false only after one coherent result" if self.language == "en" else "aria-busy yalnız tutarlı tek sonuçtan sonra false olur")

    def _draw_storage_reliability_boundaries(self, c):
        entries = [
            ("SCOPE", "who can see it?", 8, 49, PALE_BLUE, BLUE),
            ("QUOTA", "how much fits?", 91, 49, PALE_GOLD, HexColor("#B06A2F")),
            ("RETENTION", "may it be evicted?", 8, 23, PALE_TEAL, TEAL),
            ("AUTHORITY", "may it be trusted?", 91, 23, WHITE, NAVY),
        ]
        for title, detail, x, y, fill, stroke in entries:
            self._box(c, x * mm, y * mm, 73 * mm, 17 * mm, title, fill=fill, stroke=stroke, size=6.0)
            c.setFillColor(MUTED); c.setFont("BookSans", 5.0)
            c.drawCentredString((x + 36.5) * mm, (y - 5) * mm, self._t(detail))
        c.setFillColor(INK); c.setFont("BookSans-Bold", 5.2)
        c.drawCentredString(self.width / 2, 12 * mm, "Persistence answers only one part of the storage decision" if self.language == "en" else "Kalıcılık depolama kararının yalnız bir bölümünü yanıtlar")


class BookDocTemplate(BaseDocTemplate):
    def __init__(self, filename: Path, **kwargs):
        super().__init__(str(filename), **kwargs)
        self._heading_counter = 0

    def beforeDocument(self) -> None:
        self._heading_counter = 0

    def afterFlowable(self, flowable: Flowable) -> None:
        if not isinstance(flowable, Paragraph):
            return
        style_name = flowable.style.name
        if style_name not in {"Heading1", "Heading2", "Heading3"}:
            return
        level = {"Heading1": 0, "Heading2": 1, "Heading3": 2}[style_name]
        text = flowable.getPlainText()
        self._heading_counter += 1
        key = f"heading-{self._heading_counter}"
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(text, key, level=level, closed=level > 0)
        self.notify("TOCEntry", (level, text, self.page, key))


def draw_cover(canvas, doc) -> None:
    canvas.saveState()
    canvas.setTitle("Web Programming: From the Platform to Production - Revised Foundations Edition")
    canvas.setAuthor(AUTHOR)
    canvas.setSubject("University web programming course book")
    if not COVER_ART.exists():
        raise FileNotFoundError(f"Cover artwork not found: {COVER_ART}")
    artwork = ImageReader(str(COVER_ART))
    image_width, image_height = artwork.getSize()
    scale = max(PAGE_WIDTH / image_width, PAGE_HEIGHT / image_height)
    draw_width = image_width * scale
    draw_height = image_height * scale
    canvas.drawImage(
        artwork,
        (PAGE_WIDTH - draw_width) / 2,
        (PAGE_HEIGHT - draw_height) / 2,
        width=draw_width,
        height=draw_height,
        preserveAspectRatio=True,
        mask="auto",
    )
    canvas.setFillColor(HexColor("#061326"), alpha=0.30)
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    canvas.setFillColor(HexColor("#061326"), alpha=0.62)
    canvas.roundRect(17 * mm, PAGE_HEIGHT - 118 * mm, 113 * mm, 74 * mm, 4 * mm, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("BookSans-Bold", 27)
    canvas.drawString(24 * mm, PAGE_HEIGHT - 70 * mm, "WEB PROGRAMMING")
    canvas.setFillColor(HexColor("#8DE7F2"))
    canvas.setFont("BookSerif", 15)
    canvas.drawString(24 * mm, PAGE_HEIGHT - 84 * mm, "From the Platform to Production")
    canvas.setFillColor(PALE_GOLD)
    canvas.roundRect(24 * mm, PAGE_HEIGHT - 104 * mm, 57 * mm, 10 * mm, 2 * mm, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.setFont("BookSans-Bold", 8.5)
    canvas.drawCentredString(52.5 * mm, PAGE_HEIGHT - 100.5 * mm, "FOUNDATIONS EDITION")
    canvas.setFillColor(WHITE)
    canvas.setFont("BookSans-Bold", 12)
    canvas.drawString(24 * mm, 39 * mm, AUTHOR)
    canvas.setFont("BookSans", 8)
    canvas.drawString(24 * mm, 31 * mm, "Computer Engineering Program")
    canvas.drawString(24 * mm, 24 * mm, f"Technical review: {date.today().strftime('%d %B %Y')}")
    canvas.restoreState()


def draw_front_page(canvas, doc) -> None:
    canvas.saveState()
    canvas.setFillColor(WHITE)
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    canvas.restoreState()


def draw_body_page(canvas, doc) -> None:
    canvas.saveState()
    page_number = canvas.getPageNumber()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(LEFT_MARGIN, PAGE_HEIGHT - 14 * mm, PAGE_WIDTH - RIGHT_MARGIN, PAGE_HEIGHT - 14 * mm)
    canvas.setFont("BookSans", 7.2)
    canvas.setFillColor(MUTED)
    canvas.drawString(LEFT_MARGIN, PAGE_HEIGHT - 10.5 * mm, "WEB PROGRAMMING - FROM THE PLATFORM TO PRODUCTION")
    canvas.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, PAGE_HEIGHT - 10.5 * mm, "FOUNDATIONS EDITION")
    canvas.line(LEFT_MARGIN, 13 * mm, PAGE_WIDTH - RIGHT_MARGIN, 13 * mm)
    canvas.drawString(LEFT_MARGIN, 8.5 * mm, "Computer Engineering Program")
    canvas.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, 8.5 * mm, str(page_number))
    canvas.restoreState()


def paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(inline_markup(text), style)


def table_from_lines(lines: list[str], styles: dict[str, ParagraphStyle]) -> Table:
    rows: list[list[Paragraph]] = []
    for index, line in enumerate(lines):
        if index == 1 and re.fullmatch(r"\s*\|?\s*:?-+.*", line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        row_style = styles["table-header"] if index == 0 else styles["small"]
        rows.append([Paragraph(inline_markup(cell), row_style) for cell in cells])

    columns = len(rows[0])
    max_lengths = [
        max(len(row[column].getPlainText()) for row in rows)
        for column in range(columns)
    ]
    total = sum(max_lengths) or columns
    minimum = CONTENT_WIDTH / (columns * 1.7)
    widths = [max(minimum, CONTENT_WIDTH * length / total) for length in max_lengths]
    scale = CONTENT_WIDTH / sum(widths)
    widths = [width * scale for width in widths]

    result = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
    result.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
                ("FONTNAME", (0, 0), (-1, 0), "BookSans-Bold"),
                ("BACKGROUND", (0, 1), (-1, -1), colors.white),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE_BLUE]),
                ("GRID", (0, 0), (-1, -1), 0.4, RULE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return result


def consume_list(lines: list[str], start: int, styles: dict[str, ParagraphStyle]):
    ordered = bool(re.match(r"^\d+\.\s+", lines[start]))
    items: list[ListItem] = []
    index = start
    pattern = r"^\d+\.\s+(.*)" if ordered else r"^-\s+(.*)"
    while index < len(lines):
        match = re.match(pattern, lines[index])
        if not match:
            break
        text = match.group(1)
        index += 1
        while index < len(lines) and lines[index].startswith("   "):
            text += " " + lines[index].strip()
            index += 1
        items.append(ListItem(paragraph(text, styles["list"]), leftIndent=12))
    flowable = ListFlowable(
        items,
        bulletType="1" if ordered else "bullet",
        start="1" if ordered else "-",
        leftIndent=15,
        bulletFontName="BookSans",
        bulletFontSize=7.5,
        spaceAfter=6,
    )
    return flowable, index


def markdown_to_flowables(markdown: str, styles: dict[str, ParagraphStyle], language: str = "en") -> list[Flowable]:
    lines = normalize_text(markdown).splitlines()
    story: list[Flowable] = []
    index = 0
    first_heading = True

    while index < len(lines):
        line = lines[index].rstrip()
        if not line.strip():
            index += 1
            continue

        figure = re.fullmatch(r"<!--\s*figure:([a-z0-9-]+)\s*-->", line.strip())
        if figure:
            kind = figure.group(1)
            if kind not in ConceptFigure.captions:
                raise ValueError(f"Unknown figure kind: {kind}")
            story.extend([ConceptFigure(kind, CONTENT_WIDTH, language=language), Spacer(1, 7)])
            index += 1
            continue

        media = re.fullmatch(r"<!--\s*(?:illustration|media):([a-z0-9-]+)\s*-->", line.strip())
        if media:
            key = media.group(1)
            if key not in MEDIA_FIGURES:
                raise ValueError(f"Unknown media figure: {key}")
            media_path, media_caption = MEDIA_FIGURES[key]
            if language == "tr":
                media_path = TURKISH_MEDIA_FILES.get(key, media_path)
                media_caption = TURKISH_MEDIA_CAPTIONS.get(key, media_caption)
            if not media_path.exists():
                raise FileNotFoundError(f"Figure artwork not found: {media_path}")
            image_reader = ImageReader(str(media_path))
            image_width, image_height = image_reader.getSize()
            max_height = MEDIA_MAX_HEIGHT_MM.get(key, 145) * mm
            scale = min(CONTENT_WIDTH / image_width, max_height / image_height)
            rendered_width = image_width * scale
            rendered_height = image_height * scale
            image_flowable = RLImage(str(media_path), width=rendered_width, height=rendered_height)
            image_flowable.hAlign = "CENTER"
            story.extend([
                KeepTogether([
                    image_flowable,
                    Spacer(1, 2 * mm),
                    paragraph(media_caption, styles["caption"]),
                ]),
                Spacer(1, 5),
            ])
            index += 1
            continue

        table_caption = re.fullmatch(r"\*\*((?:Table|Tablo)\s+.+)\*\*", line.strip())
        if table_caption:
            caption = paragraph(table_caption.group(1), styles["table-caption"])
            if language == "tr":
                caption.keepWithNext = True
            story.append(caption)
            index += 1
            continue

        if line.startswith("```"):
            code_language = line[3:].strip()
            code_lines: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].startswith("```"):
                code_lines.append(lines[index])
                index += 1
            index += 1
            if code_language == "mermaid":
                story.append(WebSequenceDiagram(CONTENT_WIDTH))
                story.append(Spacer(1, 5))
            else:
                story.append(Preformatted("\n".join(code_lines), styles["code"], maxLineLength=92))
            continue

        heading = re.match(r"^(#{1,4})\s+(.*)", line)
        if heading:
            level = len(heading.group(1))
            text = heading.group(2)
            if level == 1 and not first_heading:
                story.extend([CondPageBreak(65 * mm), Spacer(1, 4 * mm)])
            story.append(paragraph(text, styles[f"h{level}"]))
            first_heading = False
            index += 1
            continue

        if line.startswith("> "):
            quote_lines = []
            while index < len(lines) and lines[index].startswith(">"):
                quote_lines.append(lines[index].lstrip("> "))
                index += 1
            story.append(paragraph(" ".join(quote_lines), styles["quote"]))
            continue

        if line.startswith("|") and index + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-+", lines[index + 1]):
            table_lines = []
            while index < len(lines) and lines[index].lstrip().startswith("|"):
                table_lines.append(lines[index])
                index += 1
            story.extend([table_from_lines(table_lines, styles), Spacer(1, 7)])
            continue

        if re.match(r"^(?:-\s+|\d+\.\s+)", line):
            list_flowable, index = consume_list(lines, index, styles)
            story.append(list_flowable)
            continue

        if re.fullmatch(r"-{3,}", line.strip()):
            story.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=8, spaceAfter=9))
            index += 1
            continue

        paragraph_lines = [line]
        index += 1
        while index < len(lines):
            next_line = lines[index].rstrip()
            if not next_line.strip():
                index += 1
                break
            if (
                next_line.startswith(("#", ">", "```", "|"))
                or re.match(r"^(?:-\s+|\d+\.\s+)", next_line)
                or re.fullmatch(r"-{3,}", next_line.strip())
            ):
                break
            paragraph_lines.append(next_line.strip())
            index += 1
        story.append(paragraph(" ".join(paragraph_lines), styles["body"]))

    return story


def author_portrait_flowables(styles: dict[str, ParagraphStyle]) -> list[Flowable]:
    candidates = [
        AUTHOR_PHOTO,
        AUTHOR_PHOTO.with_suffix(".png"),
        AUTHOR_PHOTO.with_suffix(".jpeg"),
    ]
    portrait = next((path for path in candidates if path.exists()), None)
    if portrait is None:
        return []
    image_reader = ImageReader(str(portrait))
    image_width, image_height = image_reader.getSize()
    scale = min((48 * mm) / image_width, (62 * mm) / image_height)
    image_flowable = RLImage(
        str(portrait), width=image_width * scale, height=image_height * scale
    )
    image_flowable.hAlign = "CENTER"
    return [image_flowable, Spacer(1, 4 * mm)]


def front_matter(styles: dict[str, ParagraphStyle]) -> list[Flowable]:
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(
            "TOC1",
            fontName="BookSans-Bold",
            fontSize=10,
            leading=14,
            leftIndent=0,
            firstLineIndent=0,
            textColor=NAVY,
            spaceBefore=5,
        ),
        ParagraphStyle(
            "TOC2",
            fontName="BookSans",
            fontSize=8.3,
            leading=11,
            leftIndent=10,
            firstLineIndent=0,
            textColor=INK,
        ),
        ParagraphStyle(
            "TOC3",
            fontName="BookSans",
            fontSize=7.5,
            leading=10,
            leftIndent=20,
            firstLineIndent=0,
            textColor=MUTED,
        ),
    ]
    return [
        NextPageTemplate("front"),
        PageBreak(),
        Spacer(1, 18 * mm),
        paragraph("About this edition", styles["front-title"]),
        paragraph(
            "This foundations edition contains the first three completed sessions of a comprehensive university course "
            "book: how the Web works, semantic HTML and accessibility, and professional responsive CSS. It uses the "
            "final chapter format, laboratory model, worked-answer policy, and visual system that subsequent parts follow.",
            styles["body"],
        ),
        paragraph(
            "The student edition includes full answers to formative exercises and quizzes. Secure summative variants "
            "remain in a separate access-controlled instructor supplement.",
            styles["body"],
        ),
        Spacer(1, 4 * mm),
        paragraph("How to use the book", styles["front-heading"]),
        paragraph(
            "Predict before running examples, complete each laboratory checkpoint, commit your work, and attempt every "
            "exercise before reading its solution. Treat browser tools, tests, and version history as engineering evidence.",
            styles["body"],
        ),
        Spacer(1, 4 * mm),
        paragraph("Publication information", styles["front-heading"]),
        paragraph(
            f"Revised foundations edition, 28 August 2026. Author: {AUTHOR}. Copyright (c) 2026 {AUTHOR}. Distributed under the "
            "Apache License, Version 2.0; see the repository LICENSE file. The current technical baseline targets "
            "Node.js 26 LTS.",
            styles["body"],
        ),
        PageBreak(),
        paragraph("Preface", styles["front-title"]),
        paragraph(
            "The Web is often introduced as a collection of commands: write this tag, copy that style rule, install a "
            "framework, and run a server. Those commands can produce a page, but they do not yet give a student a dependable "
            "mental model. When something fails, copied steps offer little help. This book therefore begins with smaller, "
            "more human questions. What is the browser trying to do? Which program is speaking? What information crosses the "
            "network? Which part can we observe? Only then do we name the protocol, language feature, or tool that solves the problem.",
            styles["body"],
        ),
        paragraph(
            "No previous knowledge of web development is assumed. A technical term is introduced in plain language, connected "
            "to a familiar situation, and then refined until it is precise enough for engineering work. Abbreviations are expanded "
            "when they first become important. Diagrams show relationships; examples make those relationships concrete; laboratories "
            "turn explanation into evidence. Advanced material is not separated from fundamentals by a sudden jump. It grows from the "
            "same ideas at a larger scale.",
            styles["body"],
        ),
        paragraph(
            "The continuing Campus Hub project gives the course a single thread. Students first publish a small document, then make "
            "it semantic, responsive, interactive, data-driven, secure, tested, and deployable. Each addition has a reason. The aim is "
            "not merely to finish an application, but to understand what the application asks the browser, network, server, and database to do.",
            styles["body"],
        ),
        paragraph("For students", styles["front-heading"]),
        paragraph(
            "Predict before running an example. Keep a record of what you observed and what you inferred. Attempt the exercises before "
            "reading their answers, and compare reasoning rather than memorizing a final line of code. If a paragraph feels dense, return "
            "to its concrete example and explain it aloud in your own words.",
            styles["body"],
        ),
        paragraph("For instructors", styles["front-heading"]),
        paragraph(
            "Each session is organized as a teachable sequence: motivating problem, concept model, prediction, demonstration, guided "
            "laboratory, independent transfer, debugging clinic, retrieval quiz, and reflection. The explanations are detailed enough "
            "for preparation and self-study, while checkpoints provide natural places for questions, live demonstrations, and formative assessment.",
            styles["body"],
        ),
        PageBreak(),
        paragraph("About the author", styles["front-title"]),
        *author_portrait_flowables(styles),
        paragraph(AUTHOR, styles["front-heading"]),
        paragraph(
            "Dr. Mahyar Teymournezhad is the author and curriculum designer of *Web Programming: From the Platform to Production*. "
            "He developed the book as the central reference for a university computer engineering course, with one consistent path "
            "from a student's first encounter with the Web to production-oriented full-stack engineering.",
            styles["body"],
        ),
        paragraph(
            "The authoring approach places durable concepts before fashionable tools. It treats accessibility, security, testing, "
            "version control, and professional explanation as everyday engineering responsibilities rather than optional final topics. "
            "Every laboratory is designed to leave observable evidence, and every worked answer explains why a solution is appropriate, "
            "what assumptions it makes, and where a different choice may be justified.",
            styles["body"],
        ),
        NextPageTemplate("body"),
        PageBreak(),
        paragraph("Contents", styles["toc-title"]),
        toc,
        PageBreak(),
    ]


def appendix_solution(styles: dict[str, ParagraphStyle], language: str = "en") -> list[Flowable]:
    turkish = language == "tr"
    story: list[Flowable] = [
        PageBreak(),
        paragraph("Ek A - Test edilmiş laboratuvar çözümleri" if turkish else
                  "Appendix A - Tested laboratory reference solutions", styles["h1"]),
        paragraph(
            "Bu ek, depoda sınanan çözüm dosyalarını kaynaklarından alır. Laboratuvarı "
            "tamamladıktan sonra kendi sürümünüzle karşılaştırın." if turkish else
            "These files are generated into the PDF from the same tested sources used by the repository checks. "
            "Compare it with your committed attempt only after completing the laboratory.",
            styles["body"],
        ),
    ]
    previous_week = None
    for solution_file in SOLUTION_FILES:
        week = solution_file.parent.name.replace("week-", "Hafta " if turkish else "Week ")
        if previous_week is not None and week != previous_week:
            story.append(PageBreak())
        story.append(paragraph(f"{week} - {solution_file.name}", styles["h2"]))
        story.append(Preformatted(normalize_text(solution_file.read_text(encoding="utf-8")).rstrip(), styles["code"], maxLineLength=92))
        previous_week = week
    story.extend([
        PageBreak(),
        paragraph("Ek B - Hızlı komutlar" if turkish else "Appendix B - Quick commands", styles["h1"]),
        paragraph("Ders deposunun kökünde çalışma ortamını sınayın." if turkish else
                  "In the student coursework repository, verify the supplied setup:", styles["body"]),
        Preformatted("npm test", styles["code"]),
        paragraph("Hafta 1 sunucusunu başlatın. Tarayıcıda terminalin yazdırdığı adresi açın." if turkish else
                  "Serve Week 1 at http://localhost:8000/:", styles["body"]),
        Preformatted("npm run serve:week01", styles["code"]),
        paragraph("Kitabın kaynak deposunda Türkçe PDF'yi oluşturup doğrulayın." if turkish else
                  "In the course-book source repository, verify, build, and verify this PDF edition:", styles["body"]),
        Preformatted("npm test\nnpm run pdf:tr\nnpm run pdf:tr:verify" if turkish else
                     "npm test\nnpm run pdf\nnpm run pdf:verify", styles["code"]),
    ])
    return story


def build() -> Path:
    if not CHAPTERS:
        raise FileNotFoundError("No chapter Markdown files were found.")
    register_fonts()
    styles = make_styles()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    body_frame = Frame(
        LEFT_MARGIN,
        BOTTOM_MARGIN,
        CONTENT_WIDTH,
        PAGE_HEIGHT - TOP_MARGIN - BOTTOM_MARGIN,
        id="body-frame",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    full_frame = Frame(0, 0, PAGE_WIDTH, PAGE_HEIGHT, id="full-frame", showBoundary=0)
    doc = BookDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=LEFT_MARGIN,
        rightMargin=RIGHT_MARGIN,
        topMargin=TOP_MARGIN,
        bottomMargin=BOTTOM_MARGIN,
        title="Web Programming: From the Platform to Production - Revised Foundations Edition",
        author=AUTHOR,
        subject="University web programming course book",
        creator="Reproducible ReportLab build pipeline",
    )
    doc.addPageTemplates(
        [
            PageTemplate(id="cover", frames=[full_frame], onPage=draw_cover),
            PageTemplate(id="front", frames=[body_frame], onPage=draw_front_page),
            PageTemplate(id="body", frames=[body_frame], onPage=draw_body_page),
        ]
    )

    story: list[Flowable] = [Spacer(1, 1)]
    story.extend(front_matter(styles))
    for chapter_index, chapter in enumerate(CHAPTERS):
        if chapter_index:
            story.append(PageBreak())
        story.extend(markdown_to_flowables(chapter.read_text(encoding="utf-8"), styles))
    story.extend(appendix_solution(styles))
    story.append(PageBreak())
    clinic = ROOT / "book" / "appendices" / "foundations-clinic.md"
    story.extend(markdown_to_flowables(clinic.read_text(encoding="utf-8"), styles))

    doc.multiBuild(story)
    refresh_distribution_copy(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    output = build()
    print(f"Created {output}")
