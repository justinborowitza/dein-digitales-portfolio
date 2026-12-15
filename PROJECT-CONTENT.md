# Portfolio content sources

## Praxisprojekte im Industrieumfeld

Source: Justin's descriptions in this portfolio chat on 2026-10-08.

- Mandatory internship: PKPS – System- und Technologieplanung. End date 2026-03-31; start year awaits confirmation.
- Microsoft Excel pivot analyses based on SAP exports for monthly KPI monitoring and reporting. No Power BI implementation is inferred from this work.
- Conception and fullstack implementation of a proof of concept with SharePoint backend, HTML-to-DOC interface, hierarchical text modules and hybrid input forms. No production rollout is claimed.
- Independent end-to-end implementation and introduction of a Power Apps gate application, including requirements, tests, SharePoint data source, seven-language interface, service-provider check-in/out, replacing paper forms. The user reports continued production use after the internship.
- Power Automate archives old SharePoint entries on the first of each month and clears the active list. User clarification: once a month at a scheduled time, the flow filters by date, archives entries older than one month in a SharePoint archive list, and removes those entries from the active list.
- QR-code prototype with API integration for tracking defective parts. No API vendor, REST protocol, production deployment or measured outcome is inferred.
- Seven languages support international users; this is not evidence of general accessibility compliance.

Justin confirmed on 2026-10-26 that the app is used productively by service providers on the premises, through an iPad at the gate. Providers check in when arriving and check out before leaving. The check-out search considers only existing check-ins that have not yet checked out, using targeted matching rather than exposing an open people list. Case differences are ignored and spaces removed automatically. These are concrete implementation features, not a claim of overall GDPR certification or legal compliance.

In the same conversation, Justin explicitly confirmed that public publication of anonymized footage is approved. The supplied local MP4 was reviewed, cropped, edited at 1.6x speed and stripped of audio/metadata. The final public video excludes brand/location headers, browser chrome/tenant addresses, the burned-in caption, laptop keyboard and later typed input. Header regions are strongly blurred before cropping. The public video is about 6.5 seconds at 500x300; the German-language poster is a separate reviewed crop at source time 12 seconds. The original recording and private review frames are not included in Git or the website.

## Board Magic / Ludo Club

Project architecture and status: GitHub connector inspection on 2026-10-26 of `leonwwest/ludo_club`: default-branch README, develop design index and Pen integration documentation. Flutter/Dart project with custom-painted board, local matches, bots, save/resume, private WebSocket rooms, closed Web beta. Flutter app and Ludo game are the same project, confirmed by the user.

Justin clarified on 2026-10-26 that Board Magic is a full software project developed with one colleague, that the game idea and visual concept are his, and that his responsibility covers design and visual implementation, including Pen.dev work. The colleague focuses on database, backend, tests and other technical work. Justin's own PRs additionally substantiate UI tests and developer-tooling contributions. Describe this as a joint application with complementary responsibilities; do not reduce it to occasional UI corrections or imply sole app authorship.

The GitHub PR author is `justinborowitza` and merged status was verified for:

- [PR #683](https://github.com/leonwwest/ludo_club/pull/683): account profile/privacy presentation and tests, not a claim of implementing the entire authentication backend.
- [PR #700](https://github.com/leonwwest/ludo_club/pull/700): reward Collection showroom, not reward-grant authority or full economy implementation.
- [PR #783](https://github.com/leonwwest/ludo_club/pull/783): Shop confirmation positioning and regression coverage.
- [PR #782](https://github.com/leonwwest/ludo_club/pull/782): three-/four-player turn rotation tests, not new game-rule implementation.
- [PR #664](https://github.com/leonwwest/ludo_club/pull/664): reusable result/recap UI, World accents, component catalog and tests.
- [PR #673](https://github.com/leonwwest/ludo_club/pull/673): Fire/Cool/Wow reaction animation assets, reduced-motion stills, export and validation work.
- [PR #561](https://github.com/leonwwest/ludo_club/pull/561): Tournament lobby presentation, player status and Ready/wait states. This implementation is not a claim of public Tournament activation.

The connector verified author `justinborowitza` and merged status for #664, #673, #561, #683, #700 and #783 on 2026-10-26. These six appear as selected evidence on the case study. PR #783 documents a concrete Shop confirmation hidden behind bottom navigation, its offset fix and regression tests; this supplies the problem/decision example. PR #817 (themed numeral dice) was still open during this check and is not presented as merged. Searches returned many further PRs and Issues; no total count or commit frequency is claimed.

Branch development and Cloudflare previews are grounded in Justin's prior user message in the chat titled “Ludo Club Tech Stack” and the inspected PRs. No sole app authorship, public release, comprehensive release qualification or measurable commercial success is claimed.

## Project visuals

Board Magic uses three unchanged PNG Golden test captures from the shared repository at commit `4700ed6ca0de3ebd17aa4cb65f45b6909a0101e4`: Home, active match and Collection. Local image Git blob hashes were compared with connector `fetch_file` results and match. Captions identify real Flutter test views, fixture data and development status. These are joint-project runtime surfaces, not proof that Justin alone authored each image or widget. Pforten-App uses approved anonymized original footage and a still. Provenance is in `ASSET-SOURCES.md`. Other project graphics remain schematic and do not expose company data or actual QR identifiers.

## Remaining fields

Education supplied by Justin on 2026-10-08: Wirtschaftsinformatik at the Technische Hochschule Augsburg. No degree completion, study dates or qualification title is inferred. The education is shown once as a compact profile card. No semester is displayed because it quickly becomes outdated.

The About section connects Justin's Business Informatics studies, industry internship and shared game project. On 2026-10-26 Justin selected the original hero headline “Für Aufgaben, die eine bessere Lösung verdienen.” again to match the animation. The introductory name/study eyebrow and explicit game-project paragraph are removed; the supporting paragraph describes translating manual work into applications with Power Apps, SharePoint and Power Automate. Board Magic is introduced in the project section. No additional personal biography is inferred.

The GitHub light section also contains a visual-only Lebenslauf button at Justin's request. It is a disabled button with “PDF folgt”, no URL and no fabricated resume file. A future PDF can replace it with a download link.

Further personal biography, certificates, email, LinkedIn, CV and genuine Power BI/Power Pages project examples remain open. No employers, qualifications, proficiency levels or performance statistics are invented.

## Pforten-App media

The former schematic hero graphic is replaced by the approved anonymized MP4 with standard playback controls, no autoplay and no preloading. The project card uses the reviewed still. Adjacent text explains the visible language changes and blank pedestrian/vehicle input forms. The footage is an earlier demonstration of the UI, not a recording of the productive iPad installation or proof of the search behavior; current usage/search details are supplied by Justin separately.

## ShipFlow

Quelle: Nutzerangaben vom 08.12.2026, lokales Repository „Agile Softwareentwicklung in der Praxis“ (insbesondere `web/README.md`, `docs/agil/teamvereinbarung.md` und `kurs/06_Sprint_3/tagebuch.md`) sowie die Chats „Vergleiche Jira Sprint 3 mit Deployment“ und „ShipFlow-App für Mobilgeräte gestalten“. Sechsköpfiges Studienprojekt. Justin beschreibt seinen Schwerpunkt auf Figma, Produktgestaltung und Web-Umsetzung; die Zusammenarbeit und Aufgabenorganisation erfolgen im Team über Jira. Der ursprüngliche Kursliefergegenstand ist ein Figma-Prototyp; die Web-App ist ein darauf aufbauender Entwicklungsstand. Die öffentliche Startansicht wurde am 08.12.2026 von https://shipflow-werft.pages.dev/ aufgenommen. Beispielwerte und tatsächliche Spielrunden sind zu unterscheiden. Projekt weiterhin in Entwicklung. Kein direkter Jira-Zugriff in dieser Portfolio-Sitzung; Jira-Kontext stammt aus Nutzerangaben, Repository und früheren Chats.

Nutzerpräzisierung vom 08.12.2026: Justin leitete und koordinierte die Gruppe, trieb Konzept und Umsetzung überwiegend selbst voran, entwickelte Figma-Entwürfe mit MCP und KI-Unterstützung iterativ, ließ den ersten Entwurf in JavaScript überführen und holte für die weitere Umsetzung Anforderungen aus dem Team ein. Er verantwortete auch die Multiplayer-Sitzungen und das Cloudflare-Deployment.

Pforten-App, Nutzerpräzisierung: Die Abmeldung verlangt eine Übereinstimmung von Name und Firma mit demselben aktiven Besuch; erst dann wird die Bestätigung grün und freigegeben. Die Suche zeigt keine offene Besucherliste und normalisiert Groß-/Kleinschreibung und Leerzeichen. Der genaue Power-Fx-Ausdruck ist nicht belegt; Coalesce wurde vom Nutzer als mögliche Funktion erinnert, aber nicht verifiziert.

## Strommix Deutschland

Eigenes Lernprojekt mit KI-Unterstützung. Die Auswertung reicht bis zum 10.12.2026. Das Laufprotokoll vom 14.12.2026 zeigt zwei separate Databricks-Läufe. Der Messdatenvergleich und die Codeauszüge stammen aus dem Projekt stromdaten-analyse.
