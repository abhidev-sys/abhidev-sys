<div align="center">

<img src="./assets/hero.svg?v=5" width="100%" alt="Abhishek Vishwakarma — Backend AI Engineer"/>

<br/>

<img src="./assets/heatmap.svg?v=5" width="100%" alt="Every day, in blue — Refreshed Daily"/>

<br/>

<img src="./assets/stats.svg?v=5" width="100%" alt="Last 12 Months on GitHub"/>

<br/>

<img src="./assets/bento.svg?v=5" width="100%" alt="Build, Lead, Milestones"/>

<br/>

<img src="./assets/coding.svg?v=5" width="100%" alt="What I'm coding"/>

<br/>

<a href="https://www.linkedin.com/in/abhishek-vishwakarma-86649b30b/">
  <img src="https://img.shields.io/badge/LinkedIn-2563EB?style=for-the-badge&logo=linkedin&logoColor=white"/>
</a>
<a href="https://github.com/abhidev-sys">
  <img src="https://img.shields.io/badge/GitHub-18181B?style=for-the-badge&logo=github&logoColor=white"/>
</a>
<a href="mailto:av0204200@gmail.com">
  <img src="https://img.shields.io/badge/Email-EF332B?style=for-the-badge&logo=gmail&logoColor=white"/>
</a>
<img src="https://komarev.com/ghpvc/?username=abhidev-sys&label=PROFILE%20VIEWS&color=2563EB&style=for-the-badge" alt="Profile Views"/>

<br/><br/>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

</div>

<!-- ========================================================= -->
<!--                  01 · ABOUT & EDUCATION                   -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=60A5FA&vCenter=true&width=650&height=45&lines=01+%C2%B7+About+%26+Education;01+%C2%B7+Who+I+Am+%26+What+I+Build" alt="01 About & Education"/>

I'm **Abhishek Vishwakarma**, a Pre-Final Year B.Tech student and **Backend AI Engineer Intern at FlyRank AI** based in **Jabalpur, Madhya Pradesh, India**. I focus on designing modular, scalable, and production-ready AI applications where specialized agents collaborate to search, reason, retrieve, and execute real-world workflows.

| Field | Details |
| :--- | :--- |
| **Core Focus** | Generative AI · LLM Applications · Multi-Agent Systems · Retrieval-Augmented Generation (RAG) · AI Workflow Automation · Backend Engineering |
| **University** | **Baderia Global Institute of Engineering & Management** — B.Tech, Electronics & Communication Engineering (VLSI Specialization), *2023 – Present* |
| **Schooling** | **Sanskruti The School of Excellence** |
| **Open To** | AI Engineering roles, backend AI collaborations, and open-source AI projects |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<!-- ========================================================= -->
<!--                     02 · EXPERIENCE                       -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=F87171&vCenter=true&width=650&height=45&lines=02+%C2%B7+Experience;02+%C2%B7+Production+AI+Engineering" alt="02 Experience"/>

### Backend AI Engineer — Intern · **FlyRank AI**
`Jul 2026 – Present` · *Chicago, Illinois, United States (Remote)*

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=14&duration=2600&pause=1000&color=93C5FD&vCenter=true&width=750&height=28&lines=%E2%9A%A1+STATUS%3A+ACTIVE+%7C+Building+Python+APIs+%26+LLM+Backend+Systems;+%F0%9F%9A%80+FOCUS%3A+RAG+Pipelines+%7C+AI+Agents+%7C+Next-Gen+AI+Search" alt="FlyRank Live Status"/>

- Building scalable backend applications, REST APIs, and database architectures using **Python**.
- Developing LLM-powered features implementing **Prompt Engineering**, **RAG pipelines**, and **AI Agent workflows**.
- Architecting automation systems for organic growth across classic search and next-gen AI search engines.
- Collaborating with engineering mentors and peers through production-grade builds and code reviews.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<!-- ========================================================= -->
<!--                 03 · FEATURED AI SYSTEMS                  -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=FACC15&vCenter=true&width=650&height=45&lines=03+%C2%B7+Featured+AI+Systems;03+%C2%B7+Multi-Agent+%26+RAG+Builds" alt="03 Featured AI Systems"/>

### 1. Personal Knowledge Agent (PKA) — Local-First Citation-Verified AI Second Brain
`Oct 2026 – Dec 2026` · **Python · FastAPI · PostgreSQL · pgvector · Ollama (qwen2.5:1.5b) · React · Tailwind CSS · Framer Motion** · [GitHub Repo](https://github.com/abhidev-sys/personal-knowledge-agent)

A privacy-sovereign, local-first AI knowledge engine engineered from scratch to interrogate personal notes, Markdown files, multi-page PDFs, and web articles with verifiable passage-level `[n]` citations—while seamlessly falling back to local **Ollama** inference when exploring new ideas.

<details>
<summary><b>⚡ View End-to-End Architecture, Security & Implementation Details</b></summary>

```text
Notes / PDFs / URLs ──▶ SSRF Shield & Chunker ──▶ PostgreSQL (tsvector GIN + 768-d pgvector HNSW)
                                                                       │
Cited [n] Answer / Ollama Fallback ◀── Evidence Gate & Validator ◀─────┘
```

- **Ingestion & SSRF-Shielded Pipeline:** Supports quick notes, Markdown, plain text, multi-page PDFs (`PyMuPDF` with page-number tracking & scanned-doc detection), and web bookmarks (`BeautifulSoup4`). Includes an IP-pinned SSRF fetcher blocking `localhost`/RFC1918 private IPs, Unicode NFC normalization, SHA-256 deduplication, offset-tracked chunking, and a PostgreSQL-backed async job queue.
- **Hybrid Retrieval & Tenant Isolation:** Fuses PostgreSQL `tsvector` GIN full-text keyword search with 768-dimensional `pgvector` HNSW cosine similarity and per-source diversity capping. Enforces strict multi-tenant data isolation at the schema level via composite foreign keys `(source_id, owner_id)`.
- **Evidence Gate & Opt-In Local Ollama Fallback:** Scores query-term coverage before generation and programmatically validates every `[1]`, `[2]` badge against real chunks to eliminate fabricated citations. Uncovered queries optionally route to local **Ollama (`qwen2.5:1.5b`)**, explicitly badged as *AI General Knowledge* with zero fake citations and a 1-click **`+ Save to My Sources`** action.
- **Auditable Memory & Knowledge Graph:** User-governed long-term memory (`Off`, `Suggest` approval queue, or `Auto`) with immutable `before`/`after` version diffs, typed relational graph edges (`supports`, `contradicts`, `extends`, `related_to`) backed by chunk evidence, 1-click JSON export, and cascading account deletion.
- **Security, Frontend & QA:** Hardened with Argon2 password hashing (`argon2-cffi`), SHA-256 30-day bearer tokens, and brute-force login lockout; paired with a custom **"Ink & Lime"** React + Framer Motion telemetry UI and automated `Pytest`, `Ruff`, and `Mypy` suites.
</details>

---

### 2. ResearchMind — Autonomous Multi-Agent Research Assistant
`Jun 2026 – Present` · **LangGraph · Gemini 2.5 Flash · Tavily · Firecrawl · Streamlit**

An end-to-end multi-agent research system where specialized agents collaborate via shared state to discover reliable web sources, scrape content, draft structured reports, and self-critique output quality before final delivery.

<details>
<summary><b>⚡ View Architecture & Technical Highlights</b></summary>

```text
User Query ──▶ Search Agent (Tavily) ──▶ URL Extraction ──▶ Reader Agent (Firecrawl)
                                                                     │
Final Markdown Report ◀── Critic Chain ◀── Writer Chain ◀── Combined Research State
```

- **Agentic Pipeline:** Implemented modular **LangGraph ReAct Agents** with shared state management.
- **Automated Artifacts:** Auto-saves Research Report, Search Results, Scraped Content, and Critic Review.
- **Dashboard:** Interactive **Streamlit UI** with real-time pipeline visualization, live execution logs, and downloadable Markdown reports.
</details>

---

### 3. NEXUS — Full-Stack AI Voice Assistant (JARVIS-Inspired)
`Nov 2025 – Present` · **Python · PyQt5 · Groq API · Cohere · Edge TTS · Selenium**

A real-time bilingual (**English & Hindi**) desktop voice assistant with speech intelligence, system-level task automation, and a custom animated **Arc Reactor HUD** reflecting *Listening*, *Thinking*, and *Answering* states.

<details>
<summary><b>⚡ View Architecture, Decision-Making Layer & Challenges Solved</b></summary>

- **Decision-Making Layer (`FirstLayerDMM`):** Built with **Cohere LLM** to split and classify multi-task queries across 10 categories (`general`, `realtime`, `system`, `open/close`, `generate image`, `play`, `content`, `google/youtube search`, `reminder`, `exit`).
- **Voice & Automation Stack:** Selenium + Web Speech API (STT), Microsoft Edge TTS + `pyttsx3` offline fallback, AppOpener, PyWhatKit, OS & Keyboard Controls, and `PyQt5` (`QPainter` animations).
- **Engineering Solved:** Thread-safe microphone handling, preventing infinite STT loops, concurrent multithreading, and real-time GUI ↔ backend synchronization.
</details>

---

### 4. End-to-End Medical Healthcare Chatbot (RAG)
`May 2025 – Jun 2025` · **Python · NLP · RAG · Vector DB · Machine Learning**

An AI-powered 24/7 virtual healthcare assistant supporting the patient journey from initial symptom triage to post-treatment follow-up.

- **Key Capabilities:** Symptom assessment with urgency levels, appointment scheduling, medication reminders, EHR/health records retrieval, teleconsultation support, and multilingual interaction.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>
<!-- ========================================================= -->
<!--            04 · MORE BUILDS & CORE CS ENGINEERING         -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=60A5FA&vCenter=true&width=700&height=45&lines=04+%C2%B7+More+Builds+%26+Core+CS+Engineering;04+%C2%B7+ML+Pipelines%2C+DBMS+%26+System+Design" alt="04 More Builds & Core CS"/>

| Project / Build | Stack & Engineering Highlights |
| :--- | :--- |
| **Hugging Face SmolAgents Assistant** | Deployed a CodeAgent on **Hugging Face Spaces** (`Think → Act → Observe → Repeat`) with DuckDuckGo web search, timezone lookup, and AI image generation |
| **n8n AI Food Order Service Bot** | Automated conversational food ordering workflow integrating **Google Gemini Chat Model** with **Google Sheets** for live tracking & inventory |
| **End-to-End ML Data Pipeline** | Complete data engineering pipeline: EDA, missing value & outlier analysis, One-Hot Encoding, **Pearson Correlation**, **Chi-Square Feature Selection**, and scaling ([Source Code](https://lnkd.in/gR9KUshg)) |
| **IMDb NLP Text Preprocessing Pipeline** | Built custom Pandas `.apply()` pipelines for lowercase normalization, HTML tag removal, Regex URL stripping, and punctuation handling on IMDb movie reviews |
| **Banking System ER Diagram (DBMS)** | Modeled 12 real-world banking entities (`Customer`, `Account`, `Branch`, `Transaction`, `Loan`, `Payment`, `Employee`, `ATM`, `Card`, `Merchant`, `KYC`, `Deposit`) with 1:1, 1:N, M:N & IS-A relationships |
| **Instagram High-Level System Design** | Architected end-to-end scale flow covering API Gateway, User/Post/Follow/Feed/Ranking Services, Cache, Media Storage, CDN, Queues & Workers, Fan-out, and Sharding |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<!-- ========================================================= -->
<!--          05 · LEADERSHIP, SELECTIONS & HACKATHONS         -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=F87171&vCenter=true&width=700&height=45&lines=05+%C2%B7+Leadership%2C+Selections+%26+Hackathons;05+%C2%B7+Community+%26+National+Milestones" alt="05 Leadership & Hackathons"/>

| Milestone | Organization / Event | Details |
| :--- | :--- | :--- |
| **AWS Student Builder Group Leader** | AWS / RGPV | Leading student builders in cloud computing, AWS fundamentals, and hands-on AI projects |
| **EricssonEdge Academia 3.0** | Ericsson | Selected among the **Top 1,000 students** for industry-led training in AI, 5G, and automation |
| **Amazon ML Summer School 2026** | Amazon | Shortlisted for the Selection Test covering Machine Learning, Math, DSA, and SQL |
| **Smart India Hackathon (SIH)** | Govt. of India | Built scalable, modular, user-centric prototypes under national-level competition |
| **Hackstrome Hackathon 2025** | Jaipur Engineering College | Participated in regional rapid prototyping and collaborative software engineering |
| **OpenAI × NextWave Hackathon** | OpenAI / NextWave | Explored production OpenAI API workflows, prompt engineering, and scalable AI solutions |
| **5-Day AI Agents Workshop** | Google / Kaggle | Built action-driven AI agent workflows using Google's **Agent Development Kit (ADK)** |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<!-- ========================================================= -->
<!--                    06 · TECHNICAL STACK                   -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=FACC15&vCenter=true&width=650&height=45&lines=06+%C2%B7+Technical+Stack;06+%C2%B7+Tools%2C+LLMs+%26+Infrastructure" alt="06 Technical Stack"/>

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,cpp,c,fastapi,flask,postgres,docker,aws,git,github,linux,vscode&perline=12" alt="Core Tech Icons"/>
</div>

<br/>

| Category | Technologies |
| :--- | :--- |
| **Languages** | ![Python](https://img.shields.io/badge/Python-18181B?style=flat-square&logo=python&logoColor=white) ![C++](https://img.shields.io/badge/C++-18181B?style=flat-square&logo=cplusplus&logoColor=white) ![C](https://img.shields.io/badge/C-18181B?style=flat-square&logo=c&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-18181B?style=flat-square&logo=postgresql&logoColor=white) |
| **LLMs & APIs** | ![OpenAI](https://img.shields.io/badge/OpenAI_API-2563EB?style=flat-square&logo=openai&logoColor=white) ![Gemini](https://img.shields.io/badge/Gemini_2.5_Flash-2563EB?style=flat-square&logo=googlegemini&logoColor=white) ![Groq](https://img.shields.io/badge/Groq_API-2563EB?style=flat-square) ![Cohere](https://img.shields.io/badge/Cohere-2563EB?style=flat-square) |
| **Agents & RAG** | ![LangGraph](https://img.shields.io/badge/LangGraph-18181B?style=flat-square) ![LangChain](https://img.shields.io/badge/LangChain-18181B?style=flat-square) ![OpenAI Agents SDK](https://img.shields.io/badge/OpenAI_Agents_SDK-18181B?style=flat-square) ![SmolAgents](https://img.shields.io/badge/SmolAgents-18181B?style=flat-square) ![Google ADK](https://img.shields.io/badge/Google_ADK-18181B?style=flat-square) ![Pinecone](https://img.shields.io/badge/Pinecone-18181B?style=flat-square) ![MCP](https://img.shields.io/badge/MCP-18181B?style=flat-square) ![Tavily](https://img.shields.io/badge/Tavily-18181B?style=flat-square) ![Firecrawl](https://img.shields.io/badge/Firecrawl-18181B?style=flat-square) |
| **Backend, ML & UI** | ![FastAPI](https://img.shields.io/badge/FastAPI-2563EB?style=flat-square&logo=fastapi&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-18181B?style=flat-square&logo=flask&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18181B?style=flat-square&logo=postgresql&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-18181B?style=flat-square&logo=streamlit&logoColor=white) ![PyQt5](https://img.shields.io/badge/PyQt5-18181B?style=flat-square) ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-18181B?style=flat-square&logo=scikitlearn&logoColor=white) ![n8n](https://img.shields.io/badge/n8n-18181B?style=flat-square) |
| **Cloud & Tools** | ![AWS](https://img.shields.io/badge/AWS-18181B?style=flat-square&logo=amazonaws&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-18181B?style=flat-square&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-18181B?style=flat-square&logo=git&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-18181B?style=flat-square&logo=linux&logoColor=white) ![VS Code](https://img.shields.io/badge/VS_Code-18181B?style=flat-square&logo=visualstudiocode&logoColor=white) |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<!-- ========================================================= -->
<!--                    07 · CERTIFICATIONS                    -->
<!-- ========================================================= -->

<img src="https://readme-typing-svg.demolab.com?font=Playfair+Display&weight=700&size=28&duration=2200&pause=1800&color=60A5FA&vCenter=true&width=650&height=45&lines=07+%C2%B7+Certifications;07+%C2%B7+Continuous+Learning" alt="07 Certifications"/>

- 🏅 **AI Fluency: Framework & Foundations** — *Anthropic* (Mar 2026 · Credential ID: `guky5dyfxpc8`)
- 🤖 **Hugging Face AI Agents Course (Unit 1)** — *Hugging Face* (ReAct, Tool Calling, SmolAgents, HF Spaces)
- 🧠 **Generative AI & Natural Language Processing (NLP)** — *LinkedIn Learning*
- 🗄️ **SQL Foundation for Developers** — *LinkedIn Learning*
- 🎯 **AI Workshop Certification** — *Generative AI, LLMs & Master Prompt Engineering*

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:18181B,50:2563EB,100:18181B&height=110&section=footer&text=Built+with+automated+daily+GitHub+Actions&fontSize=15&fontColor=F4F4F5&fontAlignY=68&animation=twinkling" width="100%" alt="Animated Footer"/>

<sub><a href="https://www.linkedin.com/in/abhishek-vishwakarma-86649b30b/">LinkedIn</a> · <a href="https://github.com/abhidev-sys">GitHub</a> · <a href="mailto:av0204200@gmail.com">av0204200@gmail.com</a></sub>

</div>
