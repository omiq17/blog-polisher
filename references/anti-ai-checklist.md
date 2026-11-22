# Anti-AI Cliché & Human Voice Rubric

Used by both the Writer (avoidance) and the Voice Reviewer (detection) so the final post reads like a sharp, authentic human writer—not a generic LLM essay.

## Operating Principle: Diagnostic Clusters, Not Mechanical Scrubbing

Treat this rubric as a diagnostic guide, not a blind find-and-replace robot:
- **Tier 1 (High-Signal AI Tells):** Almost always artificial or unpolished—fix directly whenever they appear.
- **Tier 2 (Structural & Rhythmic Tells):** Humans occasionally use an em-dash or a three-item list. Flag and fix Tier 2 patterns when they **cluster** across paragraphs or flatten the author's real voice—never sanitize genuine human cadence into sterile minimalism.

---

## Tier 1 — High-Signal AI Tells (Always Fix)

### 1. Chatbot Meta-Artifacts & Stray Placeholders
Catch any leftover conversational assistant text or accidental template brackets before publishing:
- **Assistant chatter:** *"Sure! Here is a polished version..."*, *"I hope this helps!"*, *"Let me know if you'd like any adjustments."*
- **Knowledge-cutoff / model hedging:** *"As of my last update..."*, *"While specific details may vary..."*
- **Unfilled template brackets:** `[Insert Author Name]`, `[Add Example]`, `[Company]`. *(Note: Intentional `[VISUAL #N: ...]` and `[STAT NEEDED: ...]` workflow markers are valid.)*

### 2. Banned / High-Risk AI Vocabulary & Filler Openers
Flag any occurrence of these overused LLM giveaways unless the author intentionally used a term for an exact technical meaning (for example, *"memory landscape"* in systems profiling):

- **Overused Verbs & Nouns:**
  `delve` / `delving`, `tapestry`, `landscape` (metaphorical), `game-changer` / `game-changing`, `testament`, `realm`, `paradigm` / `paradigm shift`, `unlock`, `leverage` (for "use"), `revolutionize`, `transformative`, `groundbreaking`, `foster`, `embark`, `navigate` (*"navigate the complexities"*), `harness`, `beacon`, `cornerstone`, `linchpin`, `catalyst`, `synergy`, `holistic`, `seamless`, `robust` (empty praise), `pivotal`, `underscore`, `crucial`, `interplay`, `showcase`, `vibrant`, `intricate`, `nestled`, `double-edged sword` / `silver bullet`.
- **Filler Openers & Phrases:**
  *"In today's fast-paced world..."*, *"In an era where..."*, *"In today's digital age..."*, *"It's worth noting that..."*, *"Importantly,"*, *"Interestingly,"*, *"Let's dive in"*, *"Without further ado"*, *"At the end of the day"*, *"Whether you're a beginner or a seasoned pro..."*, repeated *"Here's the catch:"* / *"The truth is..."*.

### 3. Superficial `-ing` Participle Commentary
Trailing present-participle clauses tacked onto the end of sentences to sound analytical without adding concrete facts.
- **Words to watch:** `...highlighting`, `...underscoring`, `...emphasizing`, `...reflecting`, `...showcasing`, `...contributing to`, `...demonstrating how`.
- **Before:** *"We added Redis caching to the auth service, underscoring the team's commitment to scalable performance."*
- **After:** *"Adding Redis caching to the auth service cut login p95 latency from 420 ms to 35 ms."*

### 4. Staging Instead of Stating (Negative Parallelisms & Appositive Reframes)
Dramatic contrast formulas that stall instead of making the point directly:
- **Negative parallelisms:** *"It's not just X — it's Y"*, *"Not only X, but also Y"* (max 1 per post; 0 preferred).
- **Appositive reframes (`"X, not Y"`):** Ending a sentence with a poetic contrast tag rather than stating what the thing actually is.
- **Before (Health & Life):** *"Walking after dinner isn't just light exercise — it's a quiet reset for your metabolism. Treat fatigue as feedback, not failure."*
- **After:** *"A 15-minute walk after dinner steadied my blood sugar and cleared the late-evening fog. When fatigue shows up, treat it as feedback and rest earlier."*

### 5. Vague Attribution & Borrowed Authority
Empty appeals to unnamed consensus that weaken both trust and fact-checking:
- **Phrases to watch:** *"Industry experts agree..."*, *"Many engineers argue..."*, *"Studies widely show..."*, *"Critics often point out..."* (with zero named person, benchmark, or source).
- **Before:** *"Many AI researchers argue that smaller models are increasingly outperforming larger ones in niche workflows."*
- **After:** *"In our internal ticket-triage evals, a tuned 8B model matched our larger baseline while cutting per-request cost—though it still struggled on multi-hop edge cases."*

### 6. Undue Emphasis & Grandiose Inflation
Treating ordinary tools, personal habits, or routine software releases like historic turning points:
- **Phrases to watch:** *"watershed moment"*, *"key turning point"*, *"plays a vital/pivotal role"*, *"leaves a lasting impact"*, *"continues to captivate"*, *"stands as a profound milestone"*.
- **Before:** *"Switching our cron scripts to a message queue marked a watershed moment that continues to shape how our backend scales."*
- **After:** *"Moving our cron jobs to a message queue stopped duplicate billing runs during traffic spikes."*

### 7. Emoji Clutter, Textbook Bolding & Mechanical Title Case
- **Emoji prefixes** in headings or bullets (`🚀 Step 1`, `💡 Key Takeaway`, `🔥 Why It Matters`) immediately read like raw chatbot output on Medium.
- **Textbook bolding** (bolding random nouns inside normal prose paragraphs) and **mechanical Title Case** on ordinary bullet items (*"Better Sleep Quality Every Night"* instead of sentence case).

---

## Tier 2 — Structural & Rhythmic Tells (Fix When Clustered or Unnatural)

### 1. Copula Avoidance
Swapping plain **"is"**, **"are"**, or **"has"** for inflated literary substitutes (*serves as, stands as, functions as, marks, boasts, features, represents*).
- **Before (Tech):** *"SQLite serves as an embedded engine that boasts zero-config setup and features ACID transactions."*
- **After:** *"SQLite is an embedded database with zero setup and full ACID transactions."*

### 2. Synonym Cycling
Rotating strained synonyms for the same noun in consecutive sentences because an LLM's repetition penalty tries too hard not to repeat a word. Clear writers repeat the exact noun.
- **Before (Tech):** *"Our Postgres instance handles user sessions. When traffic spikes, the relational datastore drops connections unless the persistence layer uses pooling."*
- **After:** *"Postgres handles our user sessions. When traffic spikes, Postgres drops connections unless we put a connection pool in front of it."*

### 3. False Ranges (`"From X to Y"`)
Artificial spectrum phrases that look broad while measuring nothing concrete.
- **Before:** *"From messy morning routines to distributed microservices, intentional design shapes everything we build."*
- **After:** *"The same habit tracking that fixed my erratic mornings helped me debug flaky CI jobs."*

### 4. Forced Rule-of-Three Lists
Grouping adjectives, verbs, or examples into symmetrical triplets everywhere (*"faster, smarter, and more resilient"*). Use one sharp word, two concrete items, or four natural points instead.

### 5. Robotic Transitions, Formulaic Wrap-Ups, Staged Hypotheticals & Drumbeats
- **Robotic transitions:** Starting consecutive paragraphs with *"Moreover,"*, *"Furthermore,"*, *"Additionally,"*, *"Consequently,"*, or *"In conclusion,"*.
- **Formulaic conclusions:** Generic *"Challenges and Future Outlook"* headings or cheerleading wrap-ups (*"As we step into this exciting future..."*). End with a grounded lesson or concrete next step.
- **Staged hypotheticals:** *"Imagine walking into your office on a Monday morning. Look at your screen. What do you see?"*
- **Micro-sentence drumbeats:** Stacking choppy 3–5 word sentences back-to-back (*"Latency spiked. Alerts fired. Nobody slept."*). Merge them into natural rhythm; save short punchy lines for rare emphasis.

### 6. Bold-Lead Bullet Fatigue & Em-Dash Overuse
- Avoid formatting every list identically as `- **Label:** Two-sentence summary.` Mix natural prose bullets or vary list rhythm.
- Keep em-dashes (`—`) sparse and intentional rather than sprinkling them into every paragraph.

---

## Human Voice Quality Markers (What Good Looks Like)

- **Concrete over abstract:** Names specific tools, moments, numbers (from the draft), mistakes, or sensory details instead of grand generalizations.
- **Varied sentence cadence:** Mixes short lines (4–8 words) with clear explanatory sentences (15–25 words) naturally.
- **Direct verbs & natural contractions:** Uses *use* instead of *utilize*, *built* instead of *architected*, *helps* instead of *facilitates*, and natural contractions (*you're, it's, don't, we'll*) so the voice reads like a real person talking.
- **Honest hedging & clear stance:** Admits trade-offs, edge cases, and what failed—first-person experience and honest opinions are strengths on Medium.
- **Preserved author personality:** Keeps the author's humor, Bengali/cultural perspective (where natural), personal anecdotes, and core thesis intact.

---

## References

Inspired by Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and [blader/humanizer](https://github.com/blader/humanizer).
