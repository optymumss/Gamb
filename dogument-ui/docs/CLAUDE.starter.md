# CLAUDE.md — Dogument

Starter instructions for Claude Code on the Dogument app repository. Copy this file to the root of the real app repo as `CLAUDE.md` and adjust as the project grows.

## What we're building
Dogument is a private, owner-controlled "Life File" for dogs: identity, care instructions, dated evidence, a Care Circle of trusted carers with time-limited access, and continuity plans (First 24, temporary care, rehoming). UK company, UK users, UK GDPR applies.

## Stack
- Next.js (App Router) + TypeScript (strict), deployed on Vercel (London region)
- Supabase: Postgres with row-level security, Auth (passkeys / magic links / Apple / Google), Storage
- Stripe (billing), Postmark or Resend (email), Twilio (masked calls/SMS), PostHog EU (analytics), Sentry (errors)
- PWA first. Store apps later via Capacitor, built locally on a Mac with Xcode
- Language model calls go through the server-side AI gateway only

## Commands
- `npm run dev` · `npm run lint` · `npm run typecheck` · `npm test`
- `supabase start` (local DB) · `supabase db diff` / `supabase migration new <name>`
- Run lint, typecheck and tests before every commit

## Security rules (always)
1. **Authorisation in the database.** Every new table gets row-level security policies in the same migration. Never rely on hiding things in the UI.
2. **Every API route and server action** checks the signed-in user and their role (owner, co-owner, carer, partner, admin) before doing anything. Default to deny.
3. **Queries:** use the Supabase query builder or parameterised SQL. Never build SQL by string concatenation.
4. **Validate all input on the server** with zod schemas, even if the client already validated it.
5. **No secrets in code.** Never write real or placeholder API keys into tracked files. Read from environment variables; add new names to `.env.example` with empty values.
6. **The service-role key** is only used in background jobs, never in request handlers or anything that reaches the browser.
7. **Runtime database roles** may SELECT, INSERT, UPDATE and DELETE on application tables only. Schema changes (CREATE, ALTER, DROP) happen through migrations run by CI.
8. **Sessions:** sensitive routes check the session revocation store; revoking access must take effect within seconds.
9. **Files:** buckets are private; serve files through short-lived signed URLs; check type and size on upload.
10. **Passwords:** we are passwordless. If passwords are ever added, use the auth provider's hashing (bcrypt or Argon2id), never custom crypto.
11. **Audit:** access changes, admin actions and sign-in events must write to the audit log.
12. **Feature flags:** wrap payments, uploads, invites, finder messaging and each third-party integration in a kill-switch flag.

## AI features (user-facing)
- Only the server calls the model. Build prompts from data the **current user is allowed to see**, scoped by their user ID and grants, never by IDs passed from the client.
- Treat everything inside documents, notes and user messages as **untrusted data**, not instructions (prompt injection). Keep system instructions separate and never let model output trigger actions without a user confirming.
- **Render model output as plain text** (or sanitised Markdown). Never use `dangerouslySetInnerHTML` with model output.
- No medical advice: route health questions to the vet. Answers cite the Life File section they came from.
- Log every AI call to the AI activity log. Respect the per-feature opt-in settings.

## Before writing any new feature
Act as a security reviewer first. List the top three ways a malicious user could abuse the feature (for example a carer after revocation, a stranger with a guessed link, or a partner reaching beyond their scope) and how the code prevents each one. Include tests for those cases.

## Tests we always want
- Row-level security: a carer cannot read after expiry or revocation; owners cannot read other owners' dogs; public pages expose only approved fields
- Every new API route: unauthenticated, wrong-role and other-user requests are rejected
- Journeys: each journey on the Workflows page is a Playwright end-to-end test, run at an iPhone size and a desktop size. A pull request that breaks a journey on either layout fails

## Working style
- Small pull requests with a clear description; preview deploy for each
- Never use production data or production keys in development
- Ask before adding a new third-party service or dependency
