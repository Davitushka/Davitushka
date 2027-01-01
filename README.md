<div align="center">

<img src="assets/banner.svg" alt="boot: memory://first-commit — найдено начало истории" width="100%" />

<a href="https://davitushka.github.io/"><img src="https://readme-typing-svg.demolab.com/?lines=%D0%BF%D0%B5%D1%80%D0%B2%D1%8B%D0%B9%20%D1%8F%D0%B7%D1%8B%D0%BA%3A%20lost%3Bthread-sync%20%C2%B7%20SIEM%20core%20%C2%B7%20Rust%3BQuanthomVault%20%C2%B7%20C%23%20%C2%B7%20C%2B%2B%20%C2%B7%20Rust%3B%D0%A5%D0%B0%D1%80%D1%83%20%C2%B7%20memory%20%C2%B7%20soul%20%C2%B7%20life%3Breason%3A%20%D0%BC%D0%BD%D0%B5%20%D0%B1%D1%8B%D0%BB%D0%BE%20%D1%81%D0%BA%D1%83%D1%87%D0%BD%D0%BE%3Bnow%3A%20%D1%81%D0%BE%D0%B7%D0%B4%D0%B0%D1%8E%20%D0%BC%D0%B8%D1%80%D1%8B%2C%20%D0%B2%20%D0%BA%D0%BE%D1%82%D0%BE%D1%80%D1%8B%D1%85%20%D0%BA%D1%82%D0%BE-%D1%82%D0%BE%20%D0%BC%D0%BE%D0%B6%D0%B5%D1%82%20%D0%B6%D0%B8%D1%82%D1%8C&font=JetBrains+Mono&weight=600&size=20&pause=1200&color=A7FF83&center=true&vCenter=true&width=680&height=50" alt="первый язык: lost · thread-sync · QuanthomVault · Хару · reason: мне было скучно · now: создаю миры, в которых кто-то может жить" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Davitushka/Davitushka/output/snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Davitushka/Davitushka/output/snake.svg" alt="Змея ест мою историю коммитов / snake eating my commit history" width="100%" />
</picture>

</div>

## 00 · boot / загрузка

**author: Neko** · `reason: мне было скучно` · `status: in progress_`

I started writing code because I was bored. Since then — parsers, queues, cryptography and one character who refuses to end.

🇷🇺 *Я начал писать код, потому что мне было скучно. С тех пор — парсеры, очереди, криптография и один персонаж, который отказывается заканчиваться.*

> 📖 **[first commit: история Neko](https://davitushka.github.io/)** — the whole story, from the first lost line (2015) to now / вся история — от первой потерянной строки до сегодня. Jump in: [`#systems`](https://davitushka.github.io/#systems) · [`#vault`](https://davitushka.github.io/#vault) · [`#haru`](https://davitushka.github.io/#haru)

---

## 01 · Хару / the project that didn't end

Haru started as a Telegram character with simple memory. Now she has soul, drives, a daily schedule, vision and her own virtual room. My favourite project.

🇷🇺 *Хару началась как персонаж Telegram с простой памятью. Теперь у неё есть soul, желания, распорядок дня, зрение и собственная комната. Мой любимый проект.*

- **memory** — engrams · LTM · night consolidation / память: engrams · LTM · ночная консолидация
- **soul** — drives · willpower · mood / драйвы · воля · настроение
- **life** — schedule · needs · events between messages / распорядок · потребности · события между сообщениями
- **body** — virtual room · vision · own actions / виртуальная комната · зрение · собственные действия

🤖 Public slice: **[tg-company-share](https://github.com/Davitushka/tg-company-share)** — sliced soul + memory. Story chapter: [`#haru`](https://davitushka.github.io/#haru) — releases v1.0.0 → v1.3.0 → now.

## 02 · большие системы / big systems

**[thread-sync](https://github.com/Davitushka/thread-sync)** — SIEM-Lite built from scratch.

- **Scale:** 10k → 50k EPS without a rewrite · critical alerts ≤ 30s · parse <5ms p99.
- **Core:** [`rust-parser/`](https://github.com/Davitushka/thread-sync/tree/master/rust-parser/src) · [`detection-engine-rs/`](https://github.com/Davitushka/thread-sync/blob/master/detection-engine-rs/src/engine.rs) · [`siem-portal/`](https://github.com/Davitushka/thread-sync/tree/master/siem-portal).
- **Run:** `docker compose -f deploy/docker/docker-compose.yml up -d --build` → [`docs/RUNBOOK.md`](https://github.com/Davitushka/thread-sync/blob/master/docs/RUNBOOK.md).

🇷🇺 *SIEM с нуля: Rust-парсер, React SOC-портал, ClickHouse, Kafka, Grafana. 10k → 50k EPS без переписи, алерты ≤ 30 сек, парсинг <5ms p99.* Story chapter: [`#systems`](https://davitushka.github.io/#systems).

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

## 03 · QuanthomVault / границы доверия

Encrypted-container prototype split into three trust boundaries: **C#** UI (WPF · MVVM · Dokan) → **C++** engine (containers · crypto · FFI) → **Rust** enclave (X25519 + ML-KEM-1024 · zeroize). The first working contour — virtual disk + e2e test — in one day.

🇷🇺 *Прототип шифрованного контейнера из трёх границ доверия: C# интерфейс → C++ движок → Rust анклав. Первый контур — виртуальный диск и e2e-тест — за один день.* Story chapter: [`#vault`](https://davitushka.github.io/#vault).

## 04 · stack / стек

<div align="center">

<img src="https://skillicons.dev/icons?i=rust,cpp,typescript,react,dotnet,python,docker,kubernetes,postgres,redis,kafka,grafana,prometheus,bash,powershell,vite,tauri&perline=8" alt="Tech stack icons" />

</div>

## 05 · stats / статистика

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Davitushka&show_icons=true&bg_color=0d1117&title_color=a7ff83&text_color=e7e8e5&icon_color=a7ff83&border_color=363a3e" />
  <img src="https://github-readme-stats.vercel.app/api?username=Davitushka&show_icons=true&bg_color=ecebe5&title_color=157f3d&text_color=111318&icon_color=157f3d&border_color=c9c7bd" width="440" alt="GitHub stats" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Davitushka&layout=compact&bg_color=0d1117&title_color=a7ff83&text_color=e7e8e5&border_color=363a3e&langs_count=8" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Davitushka&layout=compact&bg_color=ecebe5&title_color=157f3d&text_color=111318&border_color=c9c7bd&langs_count=8" width="360" alt="Top languages" />
</picture>

<p><em>numbers don't tell the story — <a href="https://davitushka.github.io/">the story tells the story</a> / цифры не рассказывают историю — история рассказывает</em></p>

</div>

## 06 · activity / свежие коммиты

<!--START_SECTION:activity-->
- `9fe585f` — [Davitushka](https://github.com/Davitushka/Davitushka) · Merge pull request #3 from Davitushka/arena/3bd46ce9-davitushka
- `50e5144` — [Davitushka](https://github.com/Davitushka/Davitushka) · Merge pull request #2 from Davitushka/arena/a6a0f4fa-davitushka
- `925ae84` — [Davitushka.github.io](https://github.com/Davitushka/Davitushka.github.io) · Merge pull request #9 from Davitushka/arena/84a444d7-davitushka-github-i
- `f33e55f` — [Davitushka.github.io](https://github.com/Davitushka/Davitushka.github.io) · Merge pull request #8 from Davitushka/arena/84a444d7-davitushka-github-i
- `7579126` — [Davitushka.github.io](https://github.com/Davitushka/Davitushka.github.io) · Merge pull request #7 from Davitushka/arena/84a444d7-davitushka-github-i
<!--END_SECTION:activity-->

---

## 09 · письмо / letter

`to: Neko` · `from: you` · `subject: продолжай`

If you want to talk about systems, characters or where all this is going — write.

🇷🇺 *Хочешь поговорить о системах, персонажах или о том, куда всё это движется, — пиши.*

📧 [aid128638caides@gmail.com](mailto:aid128638caides@gmail.com) · `open to` backend · real-time · observability / открыт к интересным задачам

---

<div align="center">

`commit: next` · `author: Neko` · `status: in progress_`

**История продолжается. / The story continues.**

</div>
