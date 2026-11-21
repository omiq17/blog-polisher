# Medium Rules & Compliance Checklist

Grounded in [Medium Rules](https://policy.medium.com/medium-rules-30e5502c4eb4) (including Medium's AI Content Policy and Health/Public Safety Misinformation guidelines).

Used during **Phase 4 (Review)** to protect the post from distribution limits, content removal, or account penalties.

---

## 1. AI Content Policy

Medium positions itself as a home for human storytelling and authentic lived insight.

- **AI-Assistance Disclosure:**
  - Stories incorporating substantial AI-assisted text or AI-generated imagery must disclose that assistance clearly (e.g., an editorial note at the top or bottom of the post).
  - Unlabeled AI-assisted stories risk being restricted to the author's personal network rather than distributed broadly across Medium.
- **Mandatory Captions for AI-Generated Images:**
  - Every AI-generated image included in a post **must** include a clear caption stating it was created with AI (e.g., *"Image created with AI (Google Gemini / Nano Banana)"* or *"AI-generated illustration"*).
  - Even in v1 (where visuals are planned rather than generated), the Visual & Media Plan must explicitly attach this caption requirement to every `AI Image` recommendation.
- **Zero Tolerance for AI Hallucinations & Fake Facts:**
  - Medium explicitly prohibits articles containing disprovable AI-hallucinated stories, invented statistics, fabricated quotes, non-existent studies, or distorted real-world events.
  - Any statistic, benchmark, or factual claim not explicitly sourced from the author's draft or verified in the bounded web audit must be removed or marked `[STAT NEEDED: ...]` for the author to verify.
- **No Spam or SEO Farming:**
  - Flag filler-heavy keyword stuffing, repetitive SEO headings, generic affiliate roundups, or thin summary posts that read like automated search-engine bait.

---

## 2. Public Health, Medical & Safety Misinformation

Especially critical for **Health & Life** and **Tech + Life Crossover** posts:

- **No Dangerous Pseudoscience or Disinformation:**
  - Claims affecting physical health, mental health, nutrition, medication, or public safety must **not** contradict established medical consensus (such as WHO, CDC, or peer-reviewed clinical guidelines).
- **No Unqualified Medical Prescriptions or Miracle Cures:**
  - Distinguish personal experience (*"what helped me sleep better"*) from universal medical advice (*"cures insomnia"*).
  - Flag absolute claims (*"always"*, *"guarantees"*, *"eliminates risk"*, *"replaces doctors"*) for softer, accurate framing.
- **Health Disclaimer Trigger:**
  - If the post gives actionable health, fitness, diet, supplement, or mental health advice, set `health_disclaimer_needed = true` and include a concise disclaimer in the Companion Report (and optionally at the bottom of the final draft):
    > *Disclaimer: This article reflects personal experience and general educational information—not medical advice. Consult a qualified healthcare professional before making changes to your health routine.*

---

## 3. Attribution, Originality & Respectful Discourse

- **Credit Sources Clearly:** Attribute named studies, statistics, direct quotes, and external frameworks with clear source references or `[LINK NEEDED: source]`.
- **Image Attribution:** Remind the author to include photographer credit / Unsplash attribution in the image caption for open-source stock photos.
- **Privacy & Defamation:** Flag any private individual details, confidential workplace data, or unverified accusations against real people/companies.
- **No Harmful / Hateful / Harassing Content:** Ensure tone remains constructive, respectful, and free of personal attacks.
