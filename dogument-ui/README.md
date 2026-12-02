# Dogument UI concept

Clickable, animated concept mock-ups for the Dogument pilot MVP. Dogument is a private, owner-controlled "Life File" for dogs. The mock-ups are static HTML, CSS and a little JavaScript, with no build step.

| File | What it is |
|---|---|
| `index.html` | Overview page with links to both versions |
| `mobile.html` | 30 mobile screens (8 core, 12 required for MVP, 10 good to have) |
| `web.html` | 10 desktop screens, including the admin dashboard |
| `screenshots/` | Static PNG previews |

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

**Web:** Sign in · Owner dashboard · Life File · Story & evidence with upload · Care Circle & share drawer · Carer view · Personal letter & future wishes · Tag & finder with live preview · Account (membership, security, data) · Admin dashboard

All people, numbers, prices and contact details are placeholders.
