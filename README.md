<p align="center">
  <img src="https://i.redd.it/n8agw6z2smyb1.gif" width="100%" alt="Pixel art developer room at sunset" />
</p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" /><img src="./assets/hero-light.svg" width="100%" alt="Hi, I&#x27;m Aditya Thakur. Software Engineer, Full Stack Engineer, AI Engineer" /></picture></p>

<div align="center">

### Hi, I'm Aditya Thakur

**Software Engineer · Full Stack Engineer · AI Engineer**

Full-stack engineering, distributed systems and applied AI, grounded in Electronics and Computer Engineering.

Final-year B.Tech student at SRM Institute of Science and Technology (SRMIST), Kattankulathur · Bengaluru / Chennai, India · Open to early-career opportunities · Expected graduation: May 2027

</div>

<p align="center">
  <a href="https://chatbot-integrated-portfolio.vercel.app/"><img src="./assets/btn-portfolio.svg" width="18%" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/adityabt/"><img src="./assets/btn-linkedin.svg" width="18%" alt="Linkedin" /></a>
  <a href="mailto:adityabt24@gmail.com"><img src="./assets/btn-email.svg" width="18%" alt="Email" /></a>
  <a href="https://x.com/AdityaT1105"><img src="./assets/btn-x.svg" width="18%" alt="X" /></a>
  <a href="https://www.instagram.com/adxtya.thakxr/"><img src="./assets/btn-instagram.svg" width="18%" alt="Instagram" /></a>
</p>

<p align="center"><a href="#about">About</a> · <a href="#projects">Projects</a> · <a href="#now">Now</a> · <a href="#experience">Experience</a> · <a href="#skills">Skills</a> · <a href="#research">Research</a> · <a href="#certs">Certificates</a> · <a href="#leadership">Leadership</a> · <a href="#beyond">Beyond</a> · <a href="#connect">Contact</a></p>

<a name="about"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-about-dark.svg" /><img src="./assets/h-about-light.svg" width="100%" alt="About me" /></picture></h3>

I'm a final-year Electronics and Computer Engineering student at SRMIST (CGPA 8.82/10), with industry experience through two software development internships. I build software end to end: database-backed web applications, distributed job schedulers, explainable machine learning systems, offline-first platforms, and the interfaces that make these systems usable.

My electronics background also informs my work in embedded systems and industrial communication, from Modbus-connected environmental sensors to an automated dam gate. I enjoy understanding how systems work beneath the surface, evaluating technical trade-offs, and combining reliable architecture with thoughtful product design.

I believe in learning by building, testing, experimenting and revisiting earlier projects with better engineering approaches. I'm interested in full-stack development, backend and distributed systems, system design, applied machine learning, generative and agentic AI, cloud computing, and product engineering.

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" /><img src="./assets/stats-light.svg" width="100%" alt="Software projects: 15+. Software internships: 2. CGPA: 8.82/10. Research: IEEE conference paper presented" /></picture>

My 15+ software projects count includes substantially different implementations of evolving projects and software I worked on during internships and collaborations; it does not imply that every project is a separate product, completed, or currently deployed.

**Open to:** SDE-1 / Software Engineer, Full Stack Engineer, Backend Software Engineer, AI Engineer and Product Engineer opportunities.

<a name="projects"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-projects-dark.svg" /><img src="./assets/h-projects-light.svg" width="100%" alt="Featured engineering projects" /></picture></h3>

<a href="https://distributed-job-scheduler-topaz.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/relay-dark.svg" /><img src="./assets/relay-light.svg" width="100%" alt="Relay — Distributed Job Scheduler · July 2026" /></picture></a>

<details>
<summary><b>Relay — Distributed Job Scheduler · July 2026</b></summary>
<br />

A PostgreSQL-backed job scheduling system with decoupled API, worker and scheduler/poller components. Designed for independent process deployment and database-only coordination, without Redis. The documented hosted demo co-hosts the components in a single Render service for free-tier simplicity.

- Supports **5 scheduling modes:** immediate, delayed, scheduled, recurring and batch.
- Uses `SELECT ... FOR UPDATE SKIP LOCKED` for atomic job claiming and concurrent workers, preventing simultaneous duplicate claims.
- Configurable fixed, linear and exponential backoff, dead-letter handling, recurring-job lifecycle and persistent execution history.
- Normalized **12-table** database schema, queue management, authentication and live job-status dashboard.
- Verified retry recovery and recurring-job execution; demo task execution is simulated, and atomic claiming is not a universal exactly-once execution guarantee.
- **Role:** Creator and developer.
- **Stack:** Node.js, Express, PostgreSQL, React, Vite, REST APIs, Vercel, Render.

[Source code](https://github.com/Adityabt/Relay) · [Deployed demo](https://distributed-job-scheduler-topaz.vercel.app/)

</details>

<a href="https://hire-sense-student-placement-predictor.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/hiresense-dark.svg" /><img src="./assets/hiresense-light.svg" width="100%" alt="HireSense — Explainable Student Placement Predictor · July–August 2026" /></picture></a>

<details>
<summary><b>HireSense — Explainable Student Placement Predictor · July–August 2026</b></summary>
<br />

An applied machine learning platform that predicts placement outcomes and explains the factors influencing each prediction.

- Trained CatBoost using approximately **15,200 student records** and **16 input features**, achieving **84.7% held-out test accuracy**.
- Conducted **50 Optuna tuning trials** and benchmarked CatBoost against XGBoost, LightGBM and stacking ensembles.
- Evaluated alternative datasets, rejected leakage-prone or imbalanced datasets, and retained granular features rather than overly aggregated scores.
- SHAP explanations grouped into four categories, with a React prediction and analytics dashboard backed by FastAPI.
- **Role:** Led the ML pipeline, including dataset evaluation, feature decisions, benchmarking, training, tuning and explainability; also contributed to frontend and UI/UX in a two-person collaboration.
- **Stack:** Python, CatBoost, scikit-learn, XGBoost, LightGBM, SHAP, Optuna, FastAPI, React, Vite, Tailwind CSS, Framer Motion.

[Source code](https://github.com/Adityabt/Hiresense) · [Deployed demo](https://hire-sense-student-placement-predictor.vercel.app/)

</details>

<a href="https://github.com/Adityabt/Bovision"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/bovision-dark.svg" /><img src="./assets/bovision-light.svg" width="100%" alt="BOVISION — Explainable Cattle Breed Classification · February–May 2026" /></picture></a>

<details>
<summary><b>BOVISION — Explainable Cattle Breed Classification · February–May 2026</b></summary>
<br />

My academic minor project, combining computer vision, deep learning research and application engineering.

- ResNet50 with Attention Guided Part Networks (AGPN), CBAM and Multi-View Feature Fusion (MVFF).
- **96.25% peak validation accuracy** across **5 cattle breeds** and **1,208 images**.
- Image upload and camera-based prediction, multi-view information, confidence scores, probability visualization and Grad-CAM heatmaps.
- Temperature-calibrated predictions and entropy-based rejection for uncertain or unknown breeds.
- **Role:** Led a three-person research team, coordinating development, experimentation and research documentation.
- **Stack:** Python, PyTorch, ResNet50, OpenCV, NumPy, Flask, Grad-CAM, Microsoft Azure (previous deployment).
- **Research paper:** Accepted for presentation at IEEE CHANDICON 2026 and presented at IEEE 3rd ICITEICS 2026. Publication and indexing are not confirmed.

[Source code](https://github.com/Adityabt/Bovision) · Previously deployed on Azure; current demo unavailable.

</details>

<a href="https://resqnet-1r7w.onrender.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/resqnet-dark.svg" /><img src="./assets/resqnet-light.svg" width="100%" alt="ResQNet — Offline-First Emergency Coordination · October–November 2026" /></picture></a>

<details>
<summary><b>ResQNet — Offline-First Emergency Coordination · October–November 2026</b></summary>
<br />

An academic software prototype connecting citizens, volunteers and coordinators through real-time incident coordination, resource management and role-specific interfaces.

- Three user roles, guided SOS requests, live incident tracking, volunteer task claiming and a coordinator command center.
- Operates with a hosted server or a running local host on a shared Wi-Fi network/hotspot, without requiring internet access in local mode.
- Priority scoring based on urgency, waiting time and resource criticality; manual and automatic resource-aware allocation, inventory and zone monitoring.
- Role-scoped WebSocket updates, server-side coordinator authorization, signed tokens and safeguards against concurrent duplicate claims.
- **119 automated backend tests** and physical-phone verification of local-network operation.
- **Role:** Independently designed and developed the full software system within the academic project team.
- **Stack:** Python, FastAPI, SQLite, WebSockets, REST APIs, React, TypeScript, Vite, Tailwind CSS, Framer Motion, Render.

[Source code](https://github.com/Adityabt/ResQNet) · [Deployed demo](https://resqnet-1r7w.onrender.com/)

</details>

<a href="https://algo-quizr.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/algoquizr-dark.svg" /><img src="./assets/algoquizr-light.svg" width="100%" alt="AlgoQuizr — DSA Learning Platform · June 2026" /></picture></a>

<details>
<summary><b>AlgoQuizr — DSA Learning Platform · June 2026</b></summary>
<br />

A complete rebuild of an earlier academic DSA quiz application into a modern full-stack learning product.

- **200 scenario-based questions across 10 DSA topics**, each with detailed explanations.
- Persistent quiz attempts, daily streaks, achievement badges, topic-wise analytics and progress dashboards.
- JWT authentication, protected routes, email-based password reset using Resend and separate frontend/backend deployments.
- **Role:** Creator and developer.
- **Stack:** React, TypeScript, Framer Motion, Recharts, Node.js, Express, MongoDB Atlas, JWT, Resend, Vercel, Render.

[Source code](https://github.com/Adityabt/AlgoQuizr) · [Deployed demo](https://algo-quizr.vercel.app/)

</details>

<a name="now"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-now-dark.svg" /><img src="./assets/h-now-light.svg" width="100%" alt="What I&#x27;m building now" /></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/weather-dark.svg" /><img src="./assets/weather-light.svg" width="100%" alt="Weather Nowcasting" /></picture>

<a href="https://github.com/Adityabt/Orvyn"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/orvyn-dark.svg" /><img src="./assets/orvyn-light.svg" width="100%" alt="ORVYN" /></picture></a>

<a href="https://github.com/Adityabt/portfolio"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/portfolio-dark.svg" /><img src="./assets/portfolio-light.svg" width="100%" alt="Portfolio V3" /></picture></a>

<a href="https://github.com/Adityabt/Envirosense"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/envirosense-dark.svg" /><img src="./assets/envirosense-light.svg" width="100%" alt="EnviroSense" /></picture></a>

<details>
<summary><b>What each one is and where it stands</b></summary>
<br />

| Project | Focus | Status |
| --- | --- | --- |
| **Weather Nowcasting** | Final-year major project: leading a three-person team exploring deep learning for 0–6 hour rainfall forecasts over the Tamil Nadu coast and Bay of Bengal, with temperature as a secondary target. Multi-source INSAT-3D/3DR, ERA5 and GPM IMERG data, attention-enhanced ConvLSTM and fusion modeling. Implemented a multi-source fusion model; training and forecast evaluation remain research work. A FastAPI/React dashboard is planned. | Research and implementation in progress |
| [**ORVYN**](https://github.com/Adityabt/Orvyn) | A ground-up rebuild of my original AI chatbot into an AI-powered conversational workspace. Next.js, TypeScript, Neon PostgreSQL, Drizzle ORM, Better Auth, AI SDK and shadcn/ui. Authentication, session and relational conversation infrastructure are part of the foundation; the expanded AI experience is still under development. | Rebuilding |
| [**Portfolio V3**](https://github.com/Adityabt/portfolio) | An immersive developer portfolio presented on the screen of a 3D MacBook, using Three.js and GSAP. The new design is in progress; the existing AI-integrated portfolio remains the current public portfolio link. | In development |
| [**EnviroSense**](https://github.com/Adityabt/Envirosense) | Redesigning the web monitoring interface for my completed Modbus-based temperature and humidity hardware prototype. | Hardware prototype built; web rebuild planned |

</details>

<a name="more"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-more-dark.svg" /><img src="./assets/h-more-light.svg" width="100%" alt="More projects and collaborations" /></picture></h3>

<details>
<summary>Personal, community and academic projects</summary>

| Project | Description | Timeline / links |
| --- | --- | --- |
| **EnviroSense — Industrial IoT Environmental Monitoring** | Arduino UNO, DHT22, MAX485, RS-485, Modbus RTU, Python/Pymodbus, Flask and Chart.js. Implemented and tested physical sensor readings, register-based communication and polling. Readings are transmitted as integers scaled by ten. The hosted dashboard demonstrates the interface with simulated readings rather than a live hardware connection. | March–April 2026 · [Code](https://github.com/Adityabt/Envirosense) · [Demo interface](https://envirosense-z1ov.onrender.com/) |
| **BFHL Tree Analyzer** | Node.js/Express graph-processing application with input validation, duplicate edge and multiple-parent checks, BFS connected components, DFS cycle detection, root identification, recursive tree construction, tree depth and ASCII visualization. | April 2026 · [Code](https://github.com/Adityabt/BFHL-Tree-Analyser) · [Recorded demo](https://bfhl-aditya.onrender.com/) |
| **SQAC Website** | Collaborated on the official student community platform; contributed to homepage, about page, navigation and mobile responsiveness. The shared stack includes React, Vite, Tailwind, Material UI, Framer Motion, Node.js, Express and MongoDB. | August–October 2025 · [Code](https://github.com/Adityabt/sqac-website) · [Recorded website](https://sqac-website.vercel.app/) |
| **Portfolio V1** | Earlier personal portfolio implementation. | Historical version |
| **Portfolio V2 — AI-Integrated Personal Portfolio** | Interactive project and experience showcase with a custom design system, responsive interface, animations and integrated conversational AI assistant. | [Existing portfolio](https://chatbot-integrated-portfolio.vercel.app/) |
| **AI Chatbot V1** | Original API-powered conversational application using Claude; predecessor to ORVYN (AI Chatbot V2). | May 2025 onward · [Historical deployment](https://ai-chatbot-adityabts-projects.vercel.app/) |
| **DSA Quiz App (original implementation)** | Earlier academic implementation that was later substantially rebuilt as AlgoQuizr. | Historical version |
| **YouTube Clone** | An early web-development learning project. | May–June 2024 · Historical project |

Portfolio and chatbot versions are listed to show distinct implementation work and engineering progression; ORVYN is the second version of the original chatbot, not an unrelated product.

</details>

<details>
<summary>Embedded systems and electronics</summary>

- **Electronics Dam Project — Automated Dam Operation System (2026):** Academic embedded prototype with ESP8266, water-level sensors, motorized gate actuation, LCD/I²C status and GSM alerts; demonstrated low-water/closed, medium-water/partially-open and high-water/fully-open states.
- **EnviroSense:** Physical Arduino/Modbus sensor integration combined with Python acquisition and web visualization, bridging embedded hardware and full-stack software.

</details>

<details>
<summary>Hackathon projects</summary>

- **Farmer Aid (October 2024):** Collaborative React portal linking farmers to agricultural information, government policy resources, financial-planning resources and wellbeing-support interfaces. Achieved a **Top 10 team placement at House of the Coders**. [Team repository](https://github.com/UjaanS/Homepage) · [Historical homepage](https://homepage-ofdz.vercel.app/)
- **Rhythmix (April 2025):** Collaborative Web3 music technology prototype with music discovery, artist and user dashboards, wallet connectivity, NFT marketplace and demonstration minting workflows. Built using Next.js, React, TypeScript, Tailwind, Firebase and Web3 tooling. Achieved a **Top 10 team placement at Hack the Cosmos**. Marketplace/minting flows were prototype demonstrations, not verified production blockchain transactions. [Team repository](https://github.com/Priyanshu2608/Rhythmix) · [Recorded demo](https://rhythmix-rho.vercel.app/)

</details>

<a name="experience"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-experience-dark.svg" /><img src="./assets/h-experience-light.svg" width="100%" alt="Professional experience" /></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/xyzon-dark.svg" /><img src="./assets/xyzon-light.svg" width="100%" alt="MERN Stack Developer Intern — Xyzon Innovations Pvt. Ltd." /></picture>

#### MERN Stack Developer Intern — Xyzon Innovations Pvt. Ltd.
*March–May 2026 · Chennai, India*

- Developed and delivered **30+ full-stack features**, primarily on a Learning Management System.
- Built responsive and reusable React components, dashboards, course-management interfaces and JWT authentication workflows.
- Integrated RESTful backend services and database operations using Node.js, Express and MongoDB.
- Improved frontend performance and maintainability through lazy loading, code splitting and component optimization.
- Contributed to website redesign and existing product workflow improvements.

**Projects worked on:** Learning Management System and website redesign initiatives.

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/bellwether-dark.svg" /><img src="./assets/bellwether-light.svg" width="100%" alt="Web Developer Intern — Bellwether Business Solutions Pvt. Ltd." /></picture>

#### Web Developer Intern — Bellwether Business Solutions Pvt. Ltd.
*December 2025–January 2026 · Bengaluru, India*

- Contributed to a decentralized digital identity platform and migrated **20+ React components from JavaScript to TypeScript**.
- Built authentication, onboarding and profile workflows for individuals and organizations.
- Worked on JWT authentication, role-based access, identity verification, Web3-related functionality and AI API integrations.
- Improved type safety and maintainability within an existing professional codebase.

**Project worked on:** Decentralized Identity Platform.

<a name="skills"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-skills-dark.svg" /><img src="./assets/h-skills-light.svg" width="100%" alt="Technical skills" /></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stack-dark.svg" /><img src="./assets/stack-light.svg" width="100%" alt="Icons for 40 tools from the technical skills table" /></picture>

<details>
<summary><b>Full skills table</b></summary>
<br />

| Area | Technologies and engineering knowledge |
| --- | --- |
| **Programming languages** | C, C++, Python, Java, JavaScript, TypeScript, SQL |
| **Frontend & product engineering** | React, Next.js, HTML5, CSS3, Tailwind CSS, Vite, Framer Motion, shadcn/ui, Material UI, React Router, Recharts, Chart.js, responsive design; Three.js and GSAP (Portfolio V3 in development) |
| **Backend & distributed systems** | Node.js, Express, FastAPI, Flask, REST APIs, WebSockets, JWT authentication, middleware, distributed systems, concurrency control, background-job scheduling, retry strategies, automated testing, Better Auth, Drizzle ORM |
| **Databases** | PostgreSQL, MongoDB, MongoDB Atlas, SQLite, Neon, relational modeling, normalization, row-level locking, authentication and authorization |
| **AI, ML & computer vision** | PyTorch, scikit-learn, CatBoost, XGBoost, LightGBM, SHAP, Optuna, NumPy, pandas, ResNet50, OpenCV, Grad-CAM, attention mechanisms, multi-view feature fusion, data analysis |
| **Generative AI & integrations** | OpenAI API, Claude API, Gemini API, Groq API, LLM integration, AI SDK, prompt engineering, Resend, Formspree, EmailJS |
| **Cloud, DevOps & developer tools** | Git, GitHub, Docker, Vercel, Render, Microsoft Azure, AWS fundamentals, CI/CD, Postman, VS Code, Claude Code |
| **Core CS** | DSA, OOP, DBMS, operating systems, computer networks, system design, UML, BFS, DFS, graph/tree algorithms, Agile, SDLC |
| **Embedded & electronics** | Embedded C/C++, Arduino UNO, ESP8266, microcontrollers, sensors, industrial communication, Modbus RTU, RS-485, UART, SPI, I²C, IoT, digital electronics, Verilog HDL, hardware interfacing |
| **Additional exposure** | Web3/decentralized identity, blockchain fundamentals, Kubernetes, Spring Boot, JPA, Jakarta Persistence, Maven, Redis (foundational exposure, not claimed production expertise) |

</details>

<a name="research"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-research-dark.svg" /><img src="./assets/h-research-light.svg" width="100%" alt="Research and education" /></picture></h3>

**B.Tech — Electronics and Computer Engineering**  
SRM Institute of Science and Technology, Kattankulathur · August 2023–May 2027 (expected) · **CGPA: 8.82/10**

Relevant coursework includes DSA, OOP, databases, computer networks, operating systems, deep learning, computer vision, embedded systems, digital electronics and hardware interfacing.

- **Minor project / research:** *Image Based Cattle Breed Identification using Attention Guided Part Networks and Multi-View Feature Fusion*. Led the three-member BOVISION team. Research paper accepted for presentation at IEEE CHANDICON 2026 and presented at IEEE 3rd ICITEICS 2026. Publication and indexing pending confirmation.
- **Major project / ongoing research:** *Deep Learning Based Short-Term Weather Forecasting Using Multi-Source Satellite & Meteorological Data*. Leading a three-member team researching satellite-led forecasting, attention-enhanced ConvLSTM and multi-source fusion. Planned benchmarks include persistence and optical flow, with CSI/POD/FAR for rainfall and RMSE for temperature. No forecasting-accuracy result is claimed yet.

<details>
<summary>Additional academic background</summary>

PSBB Learning Leadership Academy, Bengaluru:

- Class XII (CBSE), 2022–2023 — **75.4%**
- Class X (CBSE), 2020–2021 — **93.8%**

</details>

<a name="certs"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-certs-dark.svg" /><img src="./assets/h-certs-light.svg" width="100%" alt="Certifications, training and job simulations" /></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/certs-dark.svg" /><img src="./assets/certs-light.svg" width="100%" alt="13 completed certificates by issuer, plus AWS Certified Cloud Practitioner in preparation" /></picture>

**Cloud certification in preparation:** AWS Certified Cloud Practitioner.

<details>
<summary>Completed courses, certificates and accreditations</summary>

| Credential | Issuer | Date |
| --- | --- | --- |
| [Claude Code 101](https://verify.skilljar.com/c/e5cp35engeyy) | Anthropic | June 2026 |
| Data Analytics Essentials | Cisco Networking Academy | May 2026 |
| [Generative AI Fundamentals — Academy Accreditation](https://credentials.databricks.com/cb9f4748-2b1a-4b3e-98ff-cae4db90d104) | Databricks | February 2026 |
| AI Tools & ChatGPT Workshop | Be10x | January 2026 |
| [Microcontroller Embedded C Programming: Absolute Beginners](https://www.udemy.com/certificate/UC-92fdb3a0-c4c9-4446-b41e-fa7590f7072e/) | Udemy | November 2025 |
| [DBMS Course — Master the Fundamentals and Advanced Concepts](https://moonshot.scaler.com/s/li/S059ByZIiY) | Scaler | October 2025 |
| Fundamentals of Docker & Kubernetes | Scaler | June 2025 |
| [Verilog HDL Fundamentals for Digital Design and Verification](https://www.udemy.com/certificate/UC-74a411f8-1603-4ba1-84c2-6d6d6c5c6190/) | Udemy | November 2024 |
| [UML Unified Modeling Language](https://www.mindluster.com/student/certificate/8fa52521) | MindLuster | November 2024 |
| [Digital Logic Design: A Complete Guide](https://www.udemy.com/certificate/UC-0bf29880-6e25-42c3-91b5-dafbdf3e6e60/) | Udemy | September 2024 |
| [C Programming For Beginners — Master the C Language](https://www.udemy.com/certificate/UC-9daba4a0-3f9b-487a-aa00-11876168f559/) | Udemy | July 2024 |
| [Learn Python Programming Masterclass](https://www.udemy.com/certificate/UC-0c3a1d52-138f-4a58-89b0-4c38d5935a33/) | Udemy | May 2024 |
| [C++ Course: Learn the Essentials](https://moonshot.scaler.com/s/li/C6vQc8OzRt) | Scaler | March 2024 |

</details>

- **Wells Fargo — Software Engineering Job Simulation (Forage), July 2026:** Designed relational entity models and implemented Java/Spring Boot/JPA relationships with Maven.
- **Deloitte Australia — Technology Job Simulation (Forage), May 2026:** Python-based data reconciliation, telemetry analysis, visualization and technical problem solving.
- **Axcentra — Virtual Internship Program, February 2026:** Completed virtual training.

Job simulations and virtual training are separate from my two professional internships.

<a name="leadership"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-leadership-dark.svg" /><img src="./assets/h-leadership-light.svg" width="100%" alt="Leadership, community and hackathons" /></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/leadership-dark.svg" /><img src="./assets/leadership-light.svg" width="100%" alt="Leadership, community and hackathon highlights" /></picture>

- **Former Technical Lead — Software Quality Assurance Community (SQAC), SRMIST:** Progressed from Web Development Domain Technical Member to Associate Lead, Web Developer Lead and Technical Lead during my April 2025–June 2026 technical affiliation. Contributed to collaborative website development, technical team coordination, participant mentoring, hackathon planning and execution.
- **MINEVERSE (2025):** Technical Lead, emcee and organizing team member for a Minecraft-themed hackathon with 120 participants.
- **Hack & Hit — Second Edition (February 2026):** Technical Lead and organizing team member for a 24-hour hackathon with 120 participants; supported technical coordination, mentorship and event execution.
- **SQAC Media Domain Member (July 2025–June 2026):** Also participated in the community's media domain.
- **The Institution of Engineers (India), IEI:** Student member at SRMIST since July 2024 (as recorded in December 2026).
- **Former Head of Council — PSBB Learning Leadership Academy (Grade 12):** Coordinated student clubs and activities, represented student concerns, supported school events and addressed student gatherings.
- **Top 10 team — House of the Coders (October 2024):** Farmer Aid.
- **Top 10 team — Hack the Cosmos (April 2025):** Rhythmix.
- **VARA Foundation, Bengaluru — Community Connect:** Completed 30 hours of volunteering through educational support, creative and sports activities, and engagement with visually impaired individuals.

<a name="beyond"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-beyond-dark.svg" /><img src="./assets/h-beyond-light.svg" width="100%" alt="Beyond engineering" /></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/beyond-dark.svg" /><img src="./assets/beyond-light.svg" width="100%" alt="Karate, cricket, speedcubing, sport, art, music and gaming, cinema, languages" /></picture>

I'm an enthusiast of sports, creative arts and analytical challenges.

- **Karate:** 2nd Dan Black Belt; national-level champion in 2017; shortlisted to attend a major karate seminar in Japan in 2017.
- **Cricket:** District-level player, Bengaluru Urban, batting all-rounder.
- **Speedcubing:** Can solve 10+ types of Rubik's and twisty puzzles; 3×3 personal best of 15 seconds.
- **Other interests:** Football, badminton, table tennis, swimming, sketching, drawing, painting, visual design, gaming, music and cinema. Particularly enjoy thriller, mystery and science-fiction films.
- **Languages:** English and Hindi (fluent); German (basic).

<a name="activity"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-activity-dark.svg" /><img src="./assets/h-activity-light.svg" width="100%" alt="GitHub activity" /></picture></h3>

*Updated daily*

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg" /><img src="./assets/activity-light.svg" width="100%" alt="GitHub contribution graph for the last year, updated daily" /></picture>

[View my GitHub profile and contribution history](https://github.com/Adityabt)

<a name="connect"></a>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-connect-dark.svg" /><img src="./assets/h-connect-light.svg" width="100%" alt="Let&#x27;s connect" /></picture></h3>

I'm open to early-career opportunities in software engineering, full-stack development, backend and distributed systems, and AI engineering.

[Portfolio](https://chatbot-integrated-portfolio.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/adityabt/) · [Email](mailto:adityabt24@gmail.com) · [GitHub](https://github.com/Adityabt) · [X](https://x.com/AdityaT1105) · [Instagram](https://www.instagram.com/adxtya.thakxr/)
