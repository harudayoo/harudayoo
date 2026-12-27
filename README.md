<div align="center">

<img src="assets/hero.svg" width="100%" alt="Harold Daniel Cayan. AI engineer, full stack developer and founder." />

<a href="mailto:harolddaniel.dev@gmail.com"><img src="assets/stack/email.svg" height="30" alt="Email" /></a>
<a href="https://linkedin.com/in/haxchiidev"><img src="assets/stack/linkedin.svg" height="30" alt="LinkedIn" /></a>
<a href="https://harudayoo.github.io/Haxchii_dev.Portfolio/"><img src="assets/stack/portfolio.svg" height="30" alt="Portfolio" /></a>
<a href="https://github.com/galapagossystemsinc"><img src="assets/stack/galapagos-systems-inc.svg" height="30" alt="Galapagos Systems Inc." /></a>

<br/><br/>

<b>Full view</b> | <a href="CLEAN.md">Clean view, text only</a>

</div>

## About

I build production software with AI agents, and I build the engineering system that keeps those agents honest. A model can write code quickly. My work is everything around it: the spec it starts from, the graph it moves through, the gate it can't talk its way past, and the evidence it has to leave behind.

- **Founder** of Galapagos Systems Inc. and HCPC Technologies
- **BS Information Technology**, major in Information Security, Cum Laude
- **Based in** Davao City, Philippines, running mostly on coffee

## The AI pipeline

[**IPTCVD**](https://github.com/harudayoo/IPTCVD-Pipeline) is my open-source delivery pipeline for Claude Code. Every change goes through Idea, Plan, Test, Create, Verify and Document.

<img src="assets/pipeline.svg" width="100%" alt="The IPTCVD agent graph: 24 agents across six phases, with a gate between each phase and a feedback loop from documentation to planning." />

| Principle | How it is enforced |
|:--|:--|
| **Prompts advise, hooks decide** | Eight shell hooks sit on the agent's tool calls. With the gate closed, an edit to source code is refused, whether it comes through the editor or through `sed`, `cp` or a Python one-liner. |
| **Red before green** | The gate opens for code only after a failing test run is on record. |
| **Critique before code** | A red-team agent has to file findings against the plan, and the plan has to answer them. |
| **Reviewers can't edit** | Verification fans out to as many as five auditors in parallel. They report; they don't fix. |
| **Guards get tested too** | 247 checks cover the hooks, including the bypasses found so far. Known defects are put back on purpose to prove the tests can fail. |
| **Spend where it matters** | The strongest model is kept for judgement, such as critique and architecture. Other models do the building. |

## Graph engineering

An agent starts every task knowing nothing. I give it graphs to walk, so it doesn't have to re-read the whole codebase.

| Graph | Nodes and edges | What it is for |
|:--|:--|:--|
| **Execution graph** | Agents joined by gated phase transitions | Decides who runs next, what can run in parallel, and what evidence unlocks the next step |
| **Code graph** | Symbols and their relationships, parsed by graphify with Tree-sitter | Answers "what already does this?" and "what breaks if I change it?" Inferred edges are leads to check, never facts to cite |
| **Knowledge graph** | Notes linked to the source files they describe | Each note stores the hash of the code it was checked against, so an agent knows when a note has gone stale |

The Document phase refreshes the maps, and the next Plan starts from them.

**On a real client project:** 30 feature specs, 12 architecture decision records, 31 failing test runs logged before code was allowed, and 1,327 test cases.

## Featured work

<div align="center">

<a href="https://github.com/harudayoo/IPTCVD-Pipeline"><img width="49%" src="assets/project-iptcvd-pipeline.svg" alt="IPTCVD-Pipeline: governed multi-agent delivery pipeline" /></a>
<a href="https://github.com/galapagossystemsinc"><img width="49%" src="assets/project-galapagos-realty.svg" alt="Galapagos realty platform, private" /></a>
<a href="https://github.com/harudayoo/phoniphaleia-vs"><img width="49%" src="assets/project-phoniphaleia-vs.svg" alt="Phoniphaleia: cryptographic voting system" /></a>
<a href="https://github.com/harudayoo/Luna"><img width="49%" src="assets/project-luna.svg" alt="Luna: HR, leave and payroll platform" /></a>
<a href="https://github.com/harudayoo/DRMD-ECT-System"><img width="49%" src="assets/project-drmd-ect-system.svg" alt="DRMD-ECT: disaster cash-assistance payroll" /></a>
<a href="https://github.com/harudayoo/Paul-AWS"><img width="49%" src="assets/project-paul-aws.svg" alt="Paul-AWS: payroll management" /></a>

</div>

<details>
<summary><b>More work, including private projects</b></summary>
<br/>

| Project | What it is | Built with |
|:--|:--|:--|
| Membership platform *(private)* | Dues, reporting and a learning system for a national organisation, with role-based portals | Laravel, React, Playwright |
| Market tracker *(private)* | Chrome extension that compares a seller's listings with live market prices and sends alerts | TypeScript, Manifest V3, Vitest |
| Axiomify *(private)* | Invisible image watermarking and authentication using spread-spectrum steganography | Django, Next.js, Three.js |
| Galapagos sales system *(planning)* | Offline-friendly point of sale and inventory for small shops | Laravel, React |
| [Library lending app](https://github.com/harudayoo/Eversun-React-CRUD) | Loans, returns and overdue tracking with live updates and queued email | Laravel, React, Reverb |
| [Arduino IR Cabinet](https://github.com/harudayoo/Arduino-IR-Cabinet) | Smart cabinet opened by infrared remote | C++, Arduino |

</details>

## Tech stack

| | |
|:--|:--|
| **AI engineering** | <img src="assets/stack/claude-code.svg" height="30" alt="Claude Code" /> <img src="assets/stack/multi-agent-orchestration.svg" height="30" alt="Multi-agent orchestration" /> <img src="assets/stack/mcp-servers.svg" height="30" alt="MCP servers" /> <img src="assets/stack/agent-hooks-and-gates.svg" height="30" alt="Agent hooks and gates" /> <img src="assets/stack/context-engineering.svg" height="30" alt="Context engineering" /> <img src="assets/stack/agent-memory.svg" height="30" alt="Agent memory" /> |
| **Graphs and evidence** | <img src="assets/stack/graphify.svg" height="30" alt="graphify" /> <img src="assets/stack/tree-sitter.svg" height="30" alt="Tree-sitter" /> <img src="assets/stack/obsidian-vault.svg" height="30" alt="Obsidian vault" /> <img src="assets/stack/opentelemetry.svg" height="30" alt="OpenTelemetry" /> <img src="assets/stack/playwright-mcp.svg" height="30" alt="Playwright MCP" /> <img src="assets/stack/mutation-testing.svg" height="30" alt="Mutation testing" /> |
| **Languages** | <img src="assets/stack/typescript.svg" height="30" alt="TypeScript" /> <img src="assets/stack/javascript.svg" height="30" alt="JavaScript" /> <img src="assets/stack/python.svg" height="30" alt="Python" /> <img src="assets/stack/php.svg" height="30" alt="PHP" /> <img src="assets/stack/bash.svg" height="30" alt="Bash" /> |
| **Frontend** | <img src="assets/stack/react.svg" height="30" alt="React" /> <img src="assets/stack/next-js.svg" height="30" alt="Next.js" /> <img src="assets/stack/inertia.svg" height="30" alt="Inertia" /> <img src="assets/stack/vue-js.svg" height="30" alt="Vue.js" /> <img src="assets/stack/angular.svg" height="30" alt="Angular" /> <img src="assets/stack/tailwind-css.svg" height="30" alt="Tailwind CSS" /> <img src="assets/stack/three-js.svg" height="30" alt="Three.js" /> <img src="assets/stack/framer-motion.svg" height="30" alt="Framer Motion" /> <img src="assets/stack/anime-js.svg" height="30" alt="Anime.js" /> |
| **Backend** | <img src="assets/stack/laravel.svg" height="30" alt="Laravel" /> <img src="assets/stack/reverb.svg" height="30" alt="Reverb" /> <img src="assets/stack/node-js.svg" height="30" alt="Node.js" /> <img src="assets/stack/express.svg" height="30" alt="Express" /> <img src="assets/stack/sails-js.svg" height="30" alt="Sails.js" /> <img src="assets/stack/django.svg" height="30" alt="Django" /> <img src="assets/stack/flask.svg" height="30" alt="Flask" /> <img src="assets/stack/redis.svg" height="30" alt="Redis" /> |
| **Data** | <img src="assets/stack/postgresql.svg" height="30" alt="PostgreSQL" /> <img src="assets/stack/postgis.svg" height="30" alt="PostGIS" /> <img src="assets/stack/mysql.svg" height="30" alt="MySQL" /> <img src="assets/stack/sqlite.svg" height="30" alt="SQLite" /> <img src="assets/stack/supabase.svg" height="30" alt="Supabase" /> <img src="assets/stack/firebase.svg" height="30" alt="Firebase" /> <img src="assets/stack/prisma.svg" height="30" alt="Prisma" /> <img src="assets/stack/sequelize.svg" height="30" alt="Sequelize" /> |
| **Quality** | <img src="assets/stack/pest.svg" height="30" alt="Pest" /> <img src="assets/stack/vitest.svg" height="30" alt="Vitest" /> <img src="assets/stack/playwright.svg" height="30" alt="Playwright" /> <img src="assets/stack/phpstan.svg" height="30" alt="PHPStan" /> <img src="assets/stack/eslint.svg" height="30" alt="ESLint" /> <img src="assets/stack/shellcheck.svg" height="30" alt="ShellCheck" /> <img src="assets/stack/gitleaks.svg" height="30" alt="gitleaks" /> <img src="assets/stack/github-actions.svg" height="30" alt="GitHub Actions" /> |
| **Cloud and APIs** | <img src="assets/stack/docker.svg" height="30" alt="Docker" /> <img src="assets/stack/vercel.svg" height="30" alt="Vercel" /> <img src="assets/stack/vultr.svg" height="30" alt="Vultr" /> <img src="assets/stack/google-cloud.svg" height="30" alt="Google Cloud" /> <img src="assets/stack/stripe.svg" height="30" alt="Stripe" /> <img src="assets/stack/paymongo.svg" height="30" alt="PayMongo" /> <img src="assets/stack/resend.svg" height="30" alt="Resend" /> <img src="assets/stack/pusher.svg" height="30" alt="Pusher" /> |

## By the numbers

<div align="center">

<img width="49%" src="assets/stats.svg" alt="Commit totals across public and private repositories" />
<img width="49%" src="assets/languages.svg" alt="Languages by code size" />
<img width="100%" src="assets/activity.svg" alt="Commits per week over the last 12 months" />

<br/><br/>

<img width="100%" src="assets/snake.svg" alt="A snake eating every active day of the last 12 months" />

<sub>The cards are drawn by <a href="scripts/cards.py">a script in this repo</a>, counting my own commits in public, private and organisation repositories.</sub>

</div>

## Let's work together

Have a product to build, or a team that wants to use AI agents without losing control of its codebase? Write to me at **[harolddaniel.dev@gmail.com](mailto:harolddaniel.dev@gmail.com)**.
