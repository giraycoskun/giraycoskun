# Giray Coskun

**Software engineer in Munich · Backend systems, applied AI and cloud infrastructure**

[Portfolio](https://giraycoskun.com/) · [Home lab](https://vps.giraycoskun.dev/) · [CV](https://cv.giraycoskun.dev/cv.pdf) · [LinkedIn](https://www.linkedin.com/in/giraycoskun/) · [Email](mailto:giraycoskun.dev@gmail.com)

I build tools for problems I run into at home and at work. When I lose track of which machine runs a service, I can find it on a map I built. When I need to manage a download away from my desk, I use an app I wrote for my phone.

## Featured projects

| | Project | How it works |
| :---: | :--- | :--- |
| [<img src="icons/projects/hubblarr.png" width="48" alt="Hubblarr">](https://github.com/giraycoskun/hubblarr) | **[Hubblarr](https://github.com/giraycoskun/hubblarr)** | I manage media libraries and download queues from an iPhone or browser. A shared gateway keeps service credentials off both clients and gives each household member access to specific services. |
| [<img src="icons/projects/tally.png" width="48" alt="Tally">](https://github.com/giraycoskun/Tally) | **[Tally](https://github.com/giraycoskun/Tally)** | A habit tracker that works offline. The SwiftUI app and React web app share a data model and JSON export format, so I can move my history between devices. |
| [<img src="icons/projects/heybe.png" width="48" alt="Heybe">](https://github.com/giraycoskun/Heybe) | **[Heybe](https://github.com/giraycoskun/Heybe)** | A Python CLI for file inspection, media processing and scheduled jobs. Dry runs let me check a batch before it starts, and JSON output makes it easy to build scripts around it. [Quick start](https://giraycoskun.github.io/Heybe/getting-started/) |

**Recently updated repositories**

<!-- recent-projects:start -->

[giraycoskun.com](https://github.com/giraycoskun/giraycoskun.com) · [Tally](https://github.com/giraycoskun/Tally) · [hubblarr](https://github.com/giraycoskun/hubblarr) · [server.giraycoskun.dev](https://github.com/giraycoskun/server.giraycoskun.dev) · [Heybe](https://github.com/giraycoskun/Heybe)

<!-- recent-projects:end -->

## Inside my home lab

The [live dashboard](https://vps.giraycoskun.dev/) maps services to the machines that run them. I built the [TypeScript dashboard](https://github.com/giraycoskun/server.giraycoskun.dev) so I could move a service, change its links and update open tabs without rebuilding the site.

- **Deployments** · [Webhook Server](https://github.com/giraycoskun/webhook-server) checks GitHub signatures and runs deployment scripts in the background. A per-project lock keeps two releases from running at once.
- **Monitoring** · [Lighthouse](https://github.com/giraycoskun/lighthouse) checks Docker and systemd applications from internal and external addresses. A Go API stores application details in SQLite and reports reachability to a React dashboard.
- **Local AI** · I run language models with Ollama and use Open WebUI to interact with them.

## Applied AI and automated reasoning

I’ve worked with AI agents and retrieval-augmented generation (RAG) in university and independent projects. I built a tool that generates audio guides for museum visits and city walks. For **Fable**, I designed a German reading experience that pairs stories with comprehension questions and checks whether the text matches the learner’s level.

I also built an [Automated Reasoning API](https://github.com/giraycoskun/automated-reasoning) for constraint problems such as Sudoku. A FastAPI gateway queues jobs in RabbitMQ, Python workers run solvers in parallel, and clients subscribe to progress updates through server-sent events. [Documentation](https://giraycoskun.github.io/automated-reasoning/)

## Industry and research

At **RedRose Technology**, I managed AWS deployments for ERP software used by 200+ NGOs. At **Skyloop**, I provisioned infrastructure for client migrations with Terraform. At **Migros E-commerce**, I built backend services in Java and Spring. That mix of client work and production engineering is what draws me to **forward deployed engineering**.

At Sabancı University, I studied computer science and engineering, double-majored in economics and minored in mathematics. In the Cognitive Robotics Lab, I worked with Answer Set Programming. My graduate coursework at the Technical University of Munich included deep learning, knowledge representation and logic.

<details>
<summary><strong>Selected publications</strong> · Software testing and neural networks</summary>

- [Using Unified Combinatorial Interaction Testing for MC/DC Coverage](https://doi.org/10.1109/ICSTW55395.2022.00023) · IEEE ICST Workshops, 2022 · First author
- [CIT-daily: A Combinatorial Interaction Testing-Based Daily Build Process](https://doi.org/10.1016/j.jss.2022.111353) · Journal of Systems and Software, 2022
- [Unsupervised Adaptation of DNN for Brain-Computer Interface Spellers](https://doi.org/10.1109/SIU55565.2022.9864700) · IEEE SIU, 2022

</details>

## Away from the keyboard

<img align="right" src="icons/diver.png" width="76" alt="Scuba diver">

I’m a CMAS three-star scuba diver. On dry land, I hike in the Bavarian Alps and keep [trail notes and photos](https://giraycoskun.com/interests/). One of those hikes took me along the Schellschlicht ridge, with 1,339 metres of climbing over 15.5 km.

I log the films I watch on [Letterboxd](https://letterboxd.com/giraycoskun/) and keep my bookshelf on [Hardcover](https://hardcover.app/@giraycoskun).
