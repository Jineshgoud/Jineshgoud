<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />
  <img alt="jinesh goud" src="assets/banner.svg" width="100%" />
</picture>

# Jinesh Goud

Final-year B.Tech CSE (Cyber Security) at Anurag University, Hyderabad. I build AI agents that actually operate a computer, and I ship them in public. Founder of Aria AI.

Currently building **[Ocelot](https://github.com/Jineshgoud/ocelot-agent)**: a self-hosted computer-use agent with your model, your computer and your database, and a 2,510-test web eval suite behind it.

[LinkedIn](https://www.linkedin.com/in/jineshgoud) · [jinesh.app](https://jinesh.app) · [jinesh@jinesh.app](mailto:jinesh@jinesh.app)

---

## What I'm building

### [Ocelot](https://github.com/Jineshgoud/ocelot-agent) — self-hosted computer-use agent

The agent opens a browser, clicks, types, and finishes the task. The whole stack in a repo you run yourself: your model keys, your sandboxes, your Postgres, your phone. Every consequential action routes through an approval gate with an effect key, so a retried action can't be applied twice.

It started as a fork of [Rakazo](https://github.com/elie222/rakazo) (Apache 2.0). I rebuilt model resolution, the send path, and the live thinking/step view. Evaluation: a 2,510-test web suite plus 24/24 Playwright end-to-end, shown at the Anurag University showcase on 27 Nov 2026.

`TypeScript` `Postgres` `Prisma` `oRPC` `Playwright` `Docker` `Electron` `Expo` `MCP`

If it saves you from renting someone else's VM, a star on the repo helps more people find it.

### Trilingual voice agent — Telugu, Hindi, English

One voice on one Pipecat chassis, so switching language is not a handoff to another bot. Built for how people here actually talk: Telugu and Hindi sentences with English nouns dropped in the middle, not three separate assistants.

`Python` `Pipecat` `STT/TTS` `WebRTC`

### Dead End — documentary pipeline

Horror documentaries about real US places with unfinished stories. The channel is the output; the pipeline behind it is the work: script, narration, motion graphics and render, built on Remotion so an episode is a template and a data file, not a timeline someone drags by hand.

[YouTube @deadenddocs](https://www.youtube.com/@deadenddocs) · [Medium](https://medium.com/@jineshgoud67) · `Remotion` `React` `TypeScript`

### Find Hostel — [find-hostel.in](https://www.find-hostel.in/)

Co-founder. Hostel booking and management for students in Hyderabad, incubated at Anurag University, with around 60 hostel owners lined up to onboard.

### [egress-relay](https://github.com/Jineshgoud/egress-relay)

A GitHub Actions relay for machines that cannot reach the internet: trigger a workflow with a URL, get the response back as an artifact or a commit. Public URLs only, nothing else.

`GitHub Actions` `Python` `Shell`

---

## Stack

- **Languages** — Python · TypeScript · SQL
- **Agents** — tool use · evals · MCP · model routing · Pipecat · Playwright
- **Web** — React · Next.js · Node · oRPC · Postgres · Prisma
- **Ops** — Docker · GitHub Actions · Cloudflare · self-hosted Postgres

---

## Backed by

- **Cartesia Startups Grant** — 12 months of Scale: 96M characters a year and $300/month in agent credits (about $7,200 of value, $0 paid).
- **E2B** — $2,000 in compute credits for sandboxed agent runs.

---

## Writing and video

<!-- feed:start -->
**YouTube, Dead End**
- [Why Miami's Most Famous 5-Star Hotel Locks Its 13th Floor](https://www.youtube.com/watch?v=5fuoDfcEOVs) (Dec 4, 2026)
- [A Gangster Was Shot Dead Here in 1929. Nobody Was Ever Caught.](https://www.youtube.com/shorts/khhvRQ5yM28) (Dec 4, 2026)

**Medium**
- [The Biltmore Hotel Murder (1929): A Gangster Was Shot Dead in Front of Nearly 100 Witnesses.](https://medium.com/@jineshgoud67/the-biltmore-hotel-murder-1929-a-gangster-was-shot-dead-in-front-of-nearly-100-witnesses-a5c4054caa0e) (Dec 4, 2026)

<sub>auto-updated daily from the Dead End YouTube and Medium feeds</sub>
<!-- feed:end -->

---

## Reach me

Email is best: [jinesh@jinesh.app](mailto:jinesh@jinesh.app). Also [LinkedIn](https://www.linkedin.com/in/jineshgoud) and [jinesh.app](https://jinesh.app).

Open to conversations about agents, evals, and self-hosted infrastructure.
