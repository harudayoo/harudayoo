# Harold Daniel Cayan

**Clean view** | [Full view](README.md)

AI engineer, full stack developer and founder, based in Davao City, Philippines.

[Email me](README.md#lets-work-together) | [LinkedIn](https://linkedin.com/in/haxchiidev) | [Portfolio](https://harudayoo.github.io/Haxchii_dev.Portfolio/?view=clean) | [Galapagos Systems Inc.](https://github.com/galapagossystemsinc)

## About

I build production software with AI agents, and the engineering system that keeps those agents honest.

- Founder of Galapagos Systems Inc. and HCPC Technologies
- BS Information Technology, major in Information Security, Cum Laude

## The AI pipeline

[IPTCVD](https://github.com/harudayoo/IPTCVD-Pipeline) is my open-source delivery pipeline for Claude Code. It runs up to 24 agents through six phases, with a gate after each one.

| Phase | What opens the gate |
|:--|:--|
| Idea | A written problem statement |
| Plan | Every finding from the red-team critic answered |
| Test | A failing test run on record |
| Create | The same test run, now passing |
| Verify | Reports from as many as five auditors, who can't edit code |
| Document | Docs and code maps rebuilt for the next plan |

- Eight shell hooks enforce the gates, so an agent can't talk its way past them.
- 247 checks cover the hooks, including attempts to bypass them.

## Graph engineering

- **Execution graph:** decides which agent runs next, what can run in parallel, and what evidence unlocks the next step.
- **Code graph:** symbols and their relationships, used to find existing code and see what a change would break.
- **Knowledge graph:** notes tied to the exact code they describe, so stale notes are easy to spot.

On a real client project: 30 feature specs, 12 architecture decision records, 31 failing test runs logged before code was allowed, and 1,327 test cases.

## Projects

| Project | What it is | Built with |
|:--|:--|:--|
| [IPTCVD](https://github.com/harudayoo/IPTCVD-Pipeline) | Governed multi-agent delivery pipeline | Shell, agents, hooks, MCP |
| Galapagos realty platform *(private)* | Lots, buyers, billing, agents, payouts and maps for realty companies | Laravel, React, PostGIS |
| [Phoniphaleia](https://github.com/harudayoo/phoniphaleia-vs) | Voting system that counts ballots without opening them | Flask, Next.js, Circom, PostgreSQL |
| [Luna](https://github.com/harudayoo/Luna) | HR, leave and payroll | Laravel, React, Reverb |
| [DRMD-ECT](https://github.com/harudayoo/DRMD-ECT-System) | Cash-assistance payroll for disaster victims | Laravel, Vue, MySQL |
| [Paul-AWS](https://github.com/harudayoo/Paul-AWS) | Payroll management | Laravel, Vue |
| Membership platform *(private)* | Dues, reporting and learning for a national organisation | Laravel, React, Playwright |
| Market tracker *(private)* | Compares a seller's listings with live market prices | TypeScript, Manifest V3, Vitest |
| Axiomify *(private)* | Invisible image watermarking and authentication | Django, Next.js, Three.js |
| Galapagos sales system *(planning)* | Offline-friendly point of sale for small shops | Laravel, React |
| [Library lending app](https://github.com/harudayoo/Eversun-React-CRUD) | Loans, returns and overdue tracking | Laravel, React, Reverb |
| [Arduino IR Cabinet](https://github.com/harudayoo/Arduino-IR-Cabinet) | Smart cabinet opened by infrared remote | C++, Arduino |

## Tech stack

- **AI engineering:** Claude Code, multi-agent orchestration, MCP servers, hooks and gates, context engineering, agent memory
- **Graphs and evidence:** graphify, Tree-sitter, Obsidian, OpenTelemetry, mutation testing
- **Languages:** TypeScript, JavaScript, Python, PHP, Bash
- **Frontend:** React, Next.js, Inertia, Vue, Angular, Tailwind CSS, Three.js, Framer Motion, Anime.js
- **Backend:** Laravel, Reverb, Node.js, Express, Sails.js, Django, Flask, Redis
- **Data:** PostgreSQL, PostGIS, MySQL, SQLite, Supabase, Firebase, Prisma, Sequelize
- **Quality:** Pest, Vitest, Playwright, PHPStan, ESLint, ShellCheck, gitleaks, GitHub Actions
- **Cloud and APIs:** Docker, Vercel, Vultr, Google Cloud, Stripe, PayMongo, Resend, Pusher
