<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=7c3aed&height=220&section=header&text=Hi%2C%20I'm%20Senri&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Full-stack%20developer%20%40%20Protonoro&descSize=18&descAlignY=58&descAlign=55" width="100%" alt="Header banner" />

<a href="https://davitushka.github.io/"><img src="https://readme-typing-svg.demolab.com/?font=JetBrains+Mono&weight=600&size=22&pause=1000&color=A855F7&center=true&vCenter=true&width=560&lines=Rust+parsers+%26+real-time+pipelines;thread-sync%3A+Rust+SIEM+core;Kafka+%C2%B7+ClickHouse+%C2%B7+Grafana;%D0%A5%D0%B0%D1%80%D1%83%3A+memory%2C+soul+%26+autonomous+life" alt="What I build" /></a>

<br>

<a href="https://davitushka.github.io/"><img src="https://img.shields.io/badge/%F0%9F%9A%80%20Live%20Portfolio-first%20commit%3A%20%D0%B8%D1%81%D1%82%D0%BE%D1%80%D0%B8%D1%8F%20Neko-7c3aed?style=for-the-badge&labelColor=000000" alt="Live Portfolio — first commit: история Neko" /></a>
<a href="https://github.com/Davitushka/thread-sync"><img src="https://img.shields.io/badge/SIEM-thread--sync-22d3ee?style=for-the-badge&labelColor=000000&logo=rust" alt="thread-sync SIEM" /></a>

<br>

<a href="https://github.com/Davitushka?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FDavitushka&query=%24.public_repos&label=Public%20repos&color=7c3aed&style=for-the-badge&logo=github" alt="Public repos" /></a>

</div>

---

### About me

👋 I'm **Senri** — full-stack developer at **[Protonoro](https://protonoro.com/)** (he/him).

🔭 I build **real-time & security systems** — and characters that remember.

🚀 Focus: **Rust** parsers · **.NET** services · **React** portals · **Kafka** / **ClickHouse** data planes.

📖 **[Live portfolio](https://davitushka.github.io/)** — rebuilt as **«first commit»**: an interactive story of my path, from the first lost line of code in 2015 to SIEM, cryptography and **Хару**. Jump in: [`#systems`](https://davitushka.github.io/#systems) · [`#vault`](https://davitushka.github.io/#vault) · [`#haru`](https://davitushka.github.io/#haru).

<details>
<summary><b>🇷🇺 Обо мне (RU)</b></summary>

<br>

👋 Я **Senri** — full-stack разработчик в **[Protonoro](https://protonoro.com/)**.

🔭 Делаю real-time системы, security-инструменты и персонажей, которые помнят.

🚀 Стек: **Rust** · **.NET** · **React** · **Kafka** / **ClickHouse**.

📖 **[Портфолио](https://davitushka.github.io/)** — «first commit: история Neko»: интерактивная история от первой строки кода в 2015 до больших систем и Хару. Без фреймворков, сборщика и внешних CDN.

🔨 **[thread-sync](https://github.com/Davitushka/thread-sync)** — SIEM-Lite: Rust-парсер, React SOC-портал, ClickHouse, Kafka, Grafana.

🤖 **[tg-company-share](https://github.com/Davitushka/tg-company-share)** — публичный срез **Хару**: Telegram + LLM персонаж со sliced soul и sliced memory.

⏱ **[Protonoro Timer](https://protonoro.com/)** — таймер продуктивности (коммерческий, исходники закрыты).

</details>

---

> Sections below work like tabs — click to expand. Full experience: **[live portfolio](https://davitushka.github.io/)** — «first commit: история Neko».

<details open>
<summary><b>🛠 Technology stack</b></summary>

<br>

<div align="center">

<img src="https://skillicons.dev/icons?i=rust,cpp,typescript,react,dotnet,python,docker,kubernetes,postgres,redis,kafka,grafana,prometheus,bash,powershell,vite,tauri&perline=8" alt="Tech stack icons" />

</div>

</details>

<details>
<summary><b>🚀 Projects and architecture</b></summary>

<br>

#### [thread-sync](https://github.com/Davitushka/thread-sync) — SIEM-Lite

SIEM built from scratch: Rust parser, React SOC portal, ClickHouse, Kafka, Grafana, Docker/K8s.

- **Scale & SLA:** 10k → 50k EPS without a rewrite · critical alerts ≤ 30s · parse &lt;5ms p99 — load harness in [`stress/`](https://github.com/Davitushka/thread-sync/tree/master/stress), Rust benches in [`rust-parser/benches/`](https://github.com/Davitushka/thread-sync/tree/master/rust-parser/benches), architecture in [`docs/ARCHITECTURE.md`](https://github.com/Davitushka/thread-sync/blob/master/docs/ARCHITECTURE.md).
- **Core code:** [`rust-parser/src/`](https://github.com/Davitushka/thread-sync/tree/master/rust-parser/src) (format detection, normalization, enrichment, PII redaction) · [`detection-engine-rs/src/engine.rs`](https://github.com/Davitushka/thread-sync/blob/master/detection-engine-rs/src/engine.rs) (correlation + Sigma rules) · [`siem-portal/`](https://github.com/Davitushka/thread-sync/tree/master/siem-portal) (analyst UI + BFF).
- **Run locally:** `docker compose -f deploy/docker/docker-compose.yml up -d --build`, then `curl -s http://localhost:7000/health` — full setup in [`docs/RUNBOOK.md`](https://github.com/Davitushka/thread-sync/blob/master/docs/RUNBOOK.md).
- **In the portfolio story:** chapter [`#systems`](https://davitushka.github.io/#systems) — from "one function" thinking to "a living system".

#### QuanthomVault — security prototype

Encrypted-container prototype split into explicit trust boundaries: **C#** interface (WPF · MVVM · Dokan) → **C++** engine (containers · crypto · FFI) → **Rust** enclave (X25519 + ML-KEM-1024 · zeroize). The first working contour — virtual disk plus end-to-end test — was built in a single day.

- **In the portfolio story:** chapter [`#vault`](https://davitushka.github.io/#vault) with the first-day commit timeline.

#### Хару — the project that didn't end

Telegram + LLM character that grew from messages and simple memory into **memory → soul → life → body**: engrams & LTM with night consolidation, drives & willpower, schedule and needs between messages, and an isolated virtual room with vision and her own actions.

- **Public slice:** [tg-company-share](https://github.com/Davitushka/tg-company-share) — sliced soul + memory (Bun / TypeScript).
- **In the portfolio story:** chapter [`#haru`](https://davitushka.github.io/#haru) — the release timeline v1.0.0 → v1.3.0 → now.

#### Protonoro Timer

Full-stack productivity app at **[Protonoro](https://protonoro.com/)** — commercial, source is private.

<br>

```mermaid
flowchart LR
  apps[Apps] --> vector[Vector]
  vector --> kafka[Kafka]
  kafka --> parser["Rust parser"]
  parser --> clickhouse[ClickHouse]
  parser --> detection[Detection]
  detection --> alerting["Alertmanager / Cases"]
  detection --> portal["SOC portal"]
  clickhouse --> portal
  clickhouse --> grafana[Grafana]
```

</details>

<details>
<summary><b>📊 Stats and activity</b></summary>

<br>

<div align="center">

<img height="180" src="https://github-readme-stats.vercel.app/api?username=Davitushka&show_icons=true&theme=tokyonight&hide_border=false&border_color=7c3aed&icon_color=7c3aed&title_color=7c3aed&text_color=c9d1d9&bg_color=0d1117" alt="GitHub stats" />
<img height="180" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Davitushka&layout=compact&theme=tokyonight&hide_border=false&border_color=7c3aed&title_color=7c3aed&text_color=c9d1d9&bg_color=0d1117&langs_count=8" alt="Top languages" />

<br>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=Davitushka&theme=tokyo-night&hide_border=true&color=7c3aed&line=7c3aed&point=ffffff&area=true" alt="Contribution graph" />

</div>

</details>

---

<div align="center">

**Open to backend, real-time & observability work — collaboration welcome**

<br>

📫 **Senri** · [protonoro.com](https://protonoro.com/) · [aid128638caides@gmail.com](mailto:aid128638caides@gmail.com)

</div>
