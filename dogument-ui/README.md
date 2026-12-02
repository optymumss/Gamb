# Dogument UI concept

Clickable, animated concept mock-ups for the Dogument pilot MVP. Dogument is a private, owner-controlled "Life File" for dogs. The mock-ups are static HTML, CSS and a little JavaScript, with no build step.

| File | What it is |
|---|---|
| `index.html` | Overview page with links to both versions |
| `architecture.html` | Interactive system map: every service, how they connect, key data flows, security, containment and hardening, backup and disaster recovery, launch compliance, hosting phases and app stores, building with Claude Code |
| `workflows.html` | 19 user journeys, step by step, linking each mobile screen to its desktop version |
| `docs/CLAUDE.starter.md` | Starter instructions for Claude Code on the real app repo: stack, commands, security rules, AI guardrails, threat-model-first workflow |
| `tools/walk_journeys.js` | Browser test (Playwright): follows the "next" links for every journey on both mobile and desktop and checks the route matches the Workflows page |
| `tools/build.py` | Single source of truth for the journeys: regenerates workflows.html and the previous/next links under every screen, and fails if any screen is missing |
| `mobile.html` | 76 mobile screens: every desktop screen has a mobile version except the admin dashboard |
| `web.html` | 69 desktop screens: every mobile screen has a desktop version, plus the desktop-only admin dashboard |
| `screenshots/` | Static PNG previews |

## Updating the journeys

Edit the `JOURNEYS` list in `tools/build.py`, then run `python3 tools/build.py` from this folder. It checks that every screen exists in both versions (except the admin dashboard), rewrites the navigation, and checks that captions, architecture flows and screen counts still match the journeys, that every service on the architecture map is described, connected and costed, and that every journey links to the architecture flow(s) that power it (the `FLOWS` list) and back. It stops with a list of problems if anything disagrees.

## View it

Open `index.html` in a browser. Each screen animates when it scrolls into view and has a **Replay** button.

## Approach

- **Platform:** one responsive web app, installable as a PWA. Carers open an invite link and finders scan the tag; neither needs an app or an account. Native apps come after the pilot.
- **Design system** (generated with the UI/UX Pro Max skill): Liquid Glass materials, a stone (`#1C1917`) and gold (`#A16207`) palette, Cormorant display type over the system UI font.
- **Motion:** CSS spring curves that approximate SwiftUI `.spring()`, blur-on-enter staggers, sheet and drawer depth, and swipe-to-revoke. Everything turns off under `prefers-reduced-motion`.
- **Accessibility:** 44px minimum touch targets, visible labels, SVG icons (no emoji), and visible focus rings.

## Screens

**Mobile, core:** Welcome · Owner home · Life File · Story & evidence · Share with a carer · Care Circle & access · Carer view · Found-dog page (QR tag)

**Mobile, required for MVP:** Sign in · Accept invite · Access ended · Add a dog · Edit a section (medication) · Upload a document · First 24 plan · Emergency contacts & vet · Tag & finder settings · Settings, privacy & security · Export & delete data · Membership & billing

**Mobile, good to have:** Dogs & household · Care log · Annual review · Life Book preview & order · Wallet ID card · Notifications · Health & weight · Personal letter · Handover summary · Nose-scan identity

**Mobile, AI features:** Smart document import · Voice interview onboarding · Ask about Freddie (carer assistant) · Gap check · Care log summary · Drafting help · Translated carer view · Lost-mode poster · AI transparency & controls

**Mobile, partners:** Breeder handover (new owner accepts)

**Mobile, nose-print identity:** Nose print profile · Handover verification · Identity evidence pack

**Mobile, letter, temporary care & rehoming:** Letter quick questions · Letter AI draft with live facts · Letter release settings · Arrange care start (temporary or permanent?) · Temporary care plan · Vet authorisation letter · Temporary care check-ins · Rehoming route (links to temporary care) · Transfer checklist (nose print, microchip keeper, 24h cooling-off) · New owner accepts

**Mobile, investor, partner & verification:** Pilot metrics · Growth loop · Research insights · Unit economics (live sliders) · Trust centre · Data room · Breeder portal · Dogument for Business · Partner insights · Verify a record

**Web, breeder handover:** New owner accepts from breeder (W56)

**Mobility & recovery (mobile 70–72, web W63–W65):** Overview · Fitting guide · Rehab plan

**Remembrance (mobile 73–74, web W66–W67):** Saying goodbye · Memorial

**Report a concern about a carer (mobile 75–76, web W68–W69):** Report · Case & evidence pack

**Sign-in with Face ID (mobile 69) and Touch ID or iPhone passkey (web W62)**

**Legal, consent & errors (mobile 64–68, web W57–W61):** Create account consent · Cookie preferences · Privacy policy (draft) · Terms & refunds (draft) · Page not found

**Web, core:** Welcome · Found-dog page · Sign in · Owner dashboard · Life File · Story & evidence with upload · Care Circle & share drawer · Carer view · Personal letter & future wishes · Tag & finder with live preview · Account (membership, security, data) · Admin dashboard

**Web, investor & VC:** Pilot metrics (funnel, cohorts) · Growth loop · Research insights · Unit economics model (interactive sliders) · Trust centre · Data room index

**Web, partners & B2B:** Breeder & rescue portal · Dogument for Business · Partner insights (opt-in, aggregated)

**Web, nose-print identity:** Verify an identity record · Nose print profile · Capture handoff to iPhone · Handover verification · Identity evidence pack

**Web, letter, temporary care & rehoming:** Personal letter builder · Letter release & version history · Temporary or permanent? (decision) · Temporary care plan with live vet authorisation · Temporary care dashboard · Rehoming transfer · New owner accepts

**Web, AI features:** Smart document import · Voice interview · Ask about Freddie with sources · Gap check · Care log summary · Drafting help (side-by-side) · Translated carer view · Lost-mode poster · AI & your data (controls + activity log)

**Web, required for MVP:** Accept an invite · Access ended · Add a dog · Edit medication (side drawer) · First 24 timeline · Her people: contacts & vet (plus W1, W4, W8, W9)

**Web, good to have:** Dogs & household · Annual review · Life Book preview & order · ID card & Wallet · Activity & notifications · Health & weight · Handover sheet

## Legal drafts

The privacy policy and terms are first drafts in plain English for a UK solicitor to review. They are not final legal wording. Company details come from Dogument's public website; contact addresses are placeholders.

## Typography

- **Cormorant** for titles, dog names, big numbers and the personal letter (a deliberate "letter" style).
- **Inter** for all interface text, loaded from Google Fonts so it looks the same on every device.
- No other typefaces.

## Nose-print principles

- Dogument owns and holds the nose-print templates. There is no third-party database.
- Used for ID verification only (breeder handover, disputes, insurer checks), not lost-dog search.
- Captured with the iPhone camera. Android support is to be assessed.
- Not yet trialled, so match figures in the mock-ups are illustrative.
- Never a replacement for a microchip, and not, on its own, legal proof of ownership.

## Temporary care and rehoming

- Temporary care (any length of time) is organised with someone the owner already trusts. Dogument does not supply or vet sitters (commercial boarding generally needs a council licence).
- There is no time limit. What matters is whether the arrangement is temporary (ownership stays) or permanent (ownership transfers).
- Rehoming goes to someone the owner knows or a partner rescue. There are no public listings.
- A 24-hour cooling-off period applies, and the microchip keeper update (a legal requirement) is tracked.

## AI principles

- Answers come only from the owner's own Life File, limited to what the viewer is allowed to see, and always cite the section.
- No medical advice. The assistant points carers to the vet or the owner instead.
- Every AI feature is opt-in, with a no-training commitment from the provider and an activity log.
- AI drafts are always reviewed and accepted by the owner. Nothing is published automatically.

All people, numbers, prices and contact details are placeholders. Investor metrics are illustrative and should be replaced with real pilot data.
