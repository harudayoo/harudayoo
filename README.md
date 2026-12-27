<div align="center">

<img src="assets/hero.svg" width="100%" alt="Harold Daniel Cayan. AI engineer, full stack developer and founder." />

<a href="mailto:harolddaniel.dev@gmail.com"><img src="https://img.shields.io/badge/Email-0a0a0a?style=flat-square&logo=gmail&logoColor=4d9fff" alt="Email" /></a>
<a href="https://linkedin.com/in/haxchiidev"><img src="https://img.shields.io/badge/LinkedIn-0a0a0a?style=flat-square" alt="LinkedIn" /></a>
<a href="https://github.com/harudayoo/Haxchii_dev.Portfolio"><img src="https://img.shields.io/badge/Portfolio-0a0a0a?style=flat-square&logo=googlechrome&logoColor=4d9fff" alt="Portfolio" /></a>
<a href="https://github.com/galapagossystemsinc"><img src="https://img.shields.io/badge/Galapagos_Systems_Inc.-0a0a0a?style=flat-square&logo=github&logoColor=4d9fff" alt="Galapagos Systems Inc." /></a>

</div>

## About

I build production software with AI agents, and I build the engineering system that keeps those agents honest. A model can write code quickly. My work is everything around it: the spec it starts from, the graph it moves through, the gate it can't talk its way past, and the evidence it has to leave behind.

- **Founder** of Galapagos Systems Inc. and HCPC Technologies
- **Before that:** Eversun Software Corporation and DSWD Region XI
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
| [Eversun React CRUD](https://github.com/harudayoo/Eversun-React-CRUD) | Library lending app with live updates and queued email | Laravel, React, Reverb |
| [Arduino IR Cabinet](https://github.com/harudayoo/Arduino-IR-Cabinet) | Smart cabinet opened by infrared remote | C++, Arduino |

</details>

## Tech stack

| | |
|:--|:--|
| **AI engineering** | ![Claude Code](https://img.shields.io/badge/Claude_Code-0a0a0a?style=flat-square&logo=claude&logoColor=D97757) ![Multi-agent orchestration](https://img.shields.io/badge/Multi--agent_orchestration-0a0a0a?style=flat-square) ![MCP servers](https://img.shields.io/badge/MCP_servers-0a0a0a?style=flat-square&logo=modelcontextprotocol&logoColor=white) ![Agent hooks and gates](https://img.shields.io/badge/Agent_hooks_and_gates-0a0a0a?style=flat-square&logo=gnubash&logoColor=4EAA25) ![Context engineering](https://img.shields.io/badge/Context_engineering-0a0a0a?style=flat-square) ![Agent memory](https://img.shields.io/badge/Agent_memory-0a0a0a?style=flat-square&logo=git&logoColor=F05032) |
| **Graphs and evidence** | ![graphify](https://img.shields.io/badge/graphify-0a0a0a?style=flat-square) ![Tree-sitter](https://img.shields.io/badge/Tree--sitter-0a0a0a?style=flat-square) ![Obsidian vault](https://img.shields.io/badge/Obsidian_vault-0a0a0a?style=flat-square&logo=obsidian&logoColor=7C3AED) ![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-0a0a0a?style=flat-square&logo=opentelemetry&logoColor=white) ![Playwright MCP](https://img.shields.io/badge/Playwright_MCP-0a0a0a?style=flat-square) ![Mutation testing](https://img.shields.io/badge/Mutation_testing-0a0a0a?style=flat-square) |
| **Languages** | ![TypeScript](https://img.shields.io/badge/TypeScript-0a0a0a?style=flat-square&logo=typescript&logoColor=3178C6) ![JavaScript](https://img.shields.io/badge/JavaScript-0a0a0a?style=flat-square&logo=javascript&logoColor=F7DF1E) ![Python](https://img.shields.io/badge/Python-0a0a0a?style=flat-square&logo=python&logoColor=3776AB) ![PHP](https://img.shields.io/badge/PHP-0a0a0a?style=flat-square&logo=php&logoColor=777BB4) ![Bash](https://img.shields.io/badge/Bash-0a0a0a?style=flat-square&logo=gnubash&logoColor=4EAA25) |
| **Frontend** | ![React](https://img.shields.io/badge/React-0a0a0a?style=flat-square&logo=react&logoColor=61DAFB) ![Next.js](https://img.shields.io/badge/Next.js-0a0a0a?style=flat-square&logo=nextdotjs&logoColor=white) ![Inertia](https://img.shields.io/badge/Inertia-0a0a0a?style=flat-square&logo=inertia&logoColor=9553E9) ![Vue.js](https://img.shields.io/badge/Vue.js-0a0a0a?style=flat-square&logo=vuedotjs&logoColor=4FC08D) ![Angular](https://img.shields.io/badge/Angular-0a0a0a?style=flat-square&logo=angular&logoColor=DD0031) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-0a0a0a?style=flat-square&logo=tailwindcss&logoColor=06B6D4) ![Three.js](https://img.shields.io/badge/Three.js-0a0a0a?style=flat-square&logo=threedotjs&logoColor=white) ![Framer Motion](https://img.shields.io/badge/Framer_Motion-0a0a0a?style=flat-square&logo=framer&logoColor=white) ![Anime.js](https://img.shields.io/badge/Anime.js-0a0a0a?style=flat-square) |
| **Backend** | ![Laravel](https://img.shields.io/badge/Laravel-0a0a0a?style=flat-square&logo=laravel&logoColor=FF2D20) ![Reverb](https://img.shields.io/badge/Reverb-0a0a0a?style=flat-square) ![Node.js](https://img.shields.io/badge/Node.js-0a0a0a?style=flat-square&logo=nodedotjs&logoColor=5FA04E) ![Express](https://img.shields.io/badge/Express-0a0a0a?style=flat-square&logo=express&logoColor=white) ![Sails.js](https://img.shields.io/badge/Sails.js-0a0a0a?style=flat-square&logo=sailsdotjs&logoColor=14ACC2) ![Django](https://img.shields.io/badge/Django-0a0a0a?style=flat-square&logo=django&logoColor=44B78B) ![Flask](https://img.shields.io/badge/Flask-0a0a0a?style=flat-square&logo=flask&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-0a0a0a?style=flat-square&logo=redis&logoColor=FF4438) |
| **Data** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0a0a0a?style=flat-square&logo=postgresql&logoColor=4169E1) ![PostGIS](https://img.shields.io/badge/PostGIS-0a0a0a?style=flat-square) ![MySQL](https://img.shields.io/badge/MySQL-0a0a0a?style=flat-square&logo=mysql&logoColor=4479A1) ![SQLite](https://img.shields.io/badge/SQLite-0a0a0a?style=flat-square&logo=sqlite&logoColor=74B7E3) ![Supabase](https://img.shields.io/badge/Supabase-0a0a0a?style=flat-square&logo=supabase&logoColor=3FCF8E) ![Firebase](https://img.shields.io/badge/Firebase-0a0a0a?style=flat-square&logo=firebase&logoColor=FFCA28) ![Prisma](https://img.shields.io/badge/Prisma-0a0a0a?style=flat-square&logo=prisma&logoColor=white) ![Sequelize](https://img.shields.io/badge/Sequelize-0a0a0a?style=flat-square&logo=sequelize&logoColor=52B0E7) |
| **Quality** | ![Pest](https://img.shields.io/badge/Pest-0a0a0a?style=flat-square) ![Vitest](https://img.shields.io/badge/Vitest-0a0a0a?style=flat-square&logo=vitest&logoColor=6E9F18) ![Playwright](https://img.shields.io/badge/Playwright-0a0a0a?style=flat-square) ![PHPStan](https://img.shields.io/badge/PHPStan-0a0a0a?style=flat-square) ![ESLint](https://img.shields.io/badge/ESLint-0a0a0a?style=flat-square&logo=eslint&logoColor=4B32C3) ![ShellCheck](https://img.shields.io/badge/ShellCheck-0a0a0a?style=flat-square) ![gitleaks](https://img.shields.io/badge/gitleaks-0a0a0a?style=flat-square) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-0a0a0a?style=flat-square&logo=githubactions&logoColor=2088FF) |
| **Cloud and APIs** | ![Docker](https://img.shields.io/badge/Docker-0a0a0a?style=flat-square&logo=docker&logoColor=2496ED) ![Vercel](https://img.shields.io/badge/Vercel-0a0a0a?style=flat-square&logo=vercel&logoColor=white) ![Vultr](https://img.shields.io/badge/Vultr-0a0a0a?style=flat-square&logo=vultr&logoColor=007BFC) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-0a0a0a?style=flat-square&logo=googlecloud&logoColor=4285F4) ![Stripe](https://img.shields.io/badge/Stripe-0a0a0a?style=flat-square&logo=stripe&logoColor=635BFF) ![PayMongo](https://img.shields.io/badge/PayMongo-0a0a0a?style=flat-square) ![Resend](https://img.shields.io/badge/Resend-0a0a0a?style=flat-square&logo=resend&logoColor=white) ![Pusher](https://img.shields.io/badge/Pusher-0a0a0a?style=flat-square&logo=pusher&logoColor=white) |

## By the numbers

<div align="center">

<img width="49%" src="assets/stats.svg" alt="Commit totals across public and private repositories" />
<img width="49%" src="assets/languages.svg" alt="Languages by code size" />
<img width="100%" src="assets/activity.svg" alt="Commits per week over the last 12 months" />

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harudayoo/harudayoo/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/harudayoo/harudayoo/output/github-contribution-grid-snake.svg" />
  <img alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/harudayoo/harudayoo/output/github-contribution-grid-snake.svg" width="100%" />
</picture>

<sub>The cards are drawn by <a href="scripts/cards.py">a script in this repo</a>, counting my own commits in public, private and organisation repositories.</sub>

</div>

## Experience

| Role | Where | What I did |
|:--|:--|:--|
| **Founder** | Galapagos Systems Inc. | Building the platform and running the company: realty first, sales systems next |
| **Founder** | HCPC Technologies | Business, product direction and engineering, end to end |
| **Software Developer** | Eversun Software Corporation | React and TypeScript web applications in a professional team |
| **Backend Developer (OJT)** | DSWD Region XI | Cash-assistance payroll for disaster victims across the Davao Region |
| **BS Information Technology** | University of Southeastern Philippines | Information Security major, Cum Laude, 2025 |

## Let's work together

Have a product to build, or a team that wants to use AI agents without losing control of its codebase? Write to me at **[harolddaniel.dev@gmail.com](mailto:harolddaniel.dev@gmail.com)**.
