# Extraction Framework — How Masala Distills Wonder

> Read this if you want to understand the methodology behind Masala Skill.
> This is the full playbook — not a summary.

---

## Why This Framework Exists

Most "fun facts" are useless. They're surprising for two seconds, then forgotten. That's because they're isolated data points with no mechanism, no context, and no connection to anything else the person cares about.

Masala Skill exists to fix that. Every fact it extracts is engineered to be *sticky* — connected to a mechanism, rooted in a story, and bridged to something unexpected. The goal isn't trivia. The goal is durable understanding wrapped in wonder.

---

## The Five Research Dimensions

### Dimension 1: Origin & History

**What we're looking for:**
- Etymology of the name (what does the word actually mean?)
- First known human use or discovery
- How it traveled across cultures and trade routes
- What the world looked like before this thing existed
- The "before and after" of its discovery

**Why it matters:**
Origin stories create emotional anchors. Once someone knows that the word "salary" comes from Roman soldiers being paid in salt, they'll never forget that salt was once currency. The history makes the present strange again.

**Research approach:**
Start with etymology databases (Etymonline), then move to archaeological and historical records. Cross-check trade history against cultural adoption. Look for the gap between discovery and widespread use — that gap always has a story.

**Quality gate:**
Does this origin story make the modern version of the topic feel different? If yes, it passes.

---

### Dimension 2: The Science Layer

**What we're looking for:**
- What is actually happening at the molecular, cellular, or physical level
- The mechanism behind the observable effect
- Any surprising complexity in something that seems simple
- Active areas of scientific debate or research

**Why it matters:**
The science layer is where "interesting" becomes "astonishing." The fact that wood floats is fine. The fact that wood's cell structure is mostly air pockets, which is why a log can support a human despite being denser-seeming than water, is the kind of thing that rewires how you see trees.

**Research approach:**
Start with PubMed and Google Scholar for peer-reviewed research. Use university extension publications for accessible explanations. Prioritize papers from the last 10 years for active science. Flag anything where the science has recently changed or is still debated.

**Quality gate:**
Can you explain the mechanism in 2–3 sentences without oversimplifying? If yes, it passes.

---

### Dimension 3: Cultural Footprint

**What we're looking for:**
- How different civilizations used this thing before modern science explained it
- Mythologies, rituals, or beliefs built around the topic
- Folk medicine or traditional practices that turned out to be scientifically accurate (or hilariously wrong)
- How the topic's cultural meaning has shifted over time

**Why it matters:**
Culture shows us what humans intuited before they could prove it. Turmeric was used in Ayurvedic medicine for 4,000 years before Western science confirmed its anti-inflammatory properties. That 4,000-year head start is the story. It makes us humble about what current science might be missing.

**Research approach:**
Anthropology databases, ethnobotanical literature, religious and mythological texts. Look for cross-cultural convergence — if five unconnected civilizations all used something the same way, that's a signal worth investigating.

**Quality gate:**
Does the cultural story say something about human intuition, collective knowledge, or the limits of formal science? If yes, it passes.

---

### Dimension 4: Unexpected Connections

**What we're looking for:**
- Links between this topic and a completely unrelated field
- Industrial or technological applications most people don't know about
- Metaphors in literature, philosophy, or design that use this topic in surprising ways
- Biological or physical principles shared with seemingly unrelated things

**Why it matters:**
The unexpected bridge is the most memorable part of any knowledge skill. It's the moment that makes someone say "I never thought about it that way." These connections stick because they create new mental categories, not just new data points.

**Research approach:**
After building the core knowledge, actively look for cross-domain literature. Search "[topic] + unexpected applications" or "[topic] + biomimicry" or "[topic] + materials science." Patent databases are surprisingly useful here — engineers solve problems with unusual materials.

**Quality gate:**
Would a person who knows both fields say "yes, that connection is real and interesting"? If yes, it passes. Surface-level metaphors fail.

---

### Dimension 5: Edge Cases

**What we're looking for:**
- The most extreme version of this topic that has ever occurred
- What happens when it goes catastrophically wrong
- The record holders (biggest, smallest, oldest, fastest, rarest)
- Scientific anomalies — cases where the topic behaves contrary to expectation

**Why it matters:**
Edge cases reveal the true nature of a thing. You don't really understand water until you understand supercooled water that stays liquid at -40°C. You don't really understand fire until you understand cold fire. The edges show where our intuitions break down, which is where real understanding begins.

**Research approach:**
Guinness World Records as a starting point, then verify with primary sources. Scientific anomaly literature. Case studies from disaster reports (industrial accidents often reveal extreme behavior of materials). "What is the theoretical maximum/minimum of this?" is a good forcing question.

**Quality gate:**
Does this edge case reframe how the person thinks about the normal case? If yes, it passes.

---

## Triple-Verification Protocol

Every fact that enters a Masala Skill must pass all three gates:

### Gate 1: Cross-Source Verification
The fact must appear in at least two independent sources that are not simply republishing each other.

How to check: Find the earliest source. Then find a second source that cites a *different* original study or document. If both sources trace back to the same single study or Wikipedia article, it fails.

### Gate 2: Mechanistic Explanation
The *why* must be explainable, not just the *what*.

How to check: Can you answer "but why is that?" at least two levels deep? If the answer to "why?" is "it just is" or "researchers don't know," flag it as uncertain (still usable, but must be labeled).

### Gate 3: Non-Obviousness
A reasonably informed, curious adult should not already know this.

How to check: Would this appear in a high school textbook or introductory Wikipedia article? If yes, it's not a wonder fact — it's background knowledge. Cut it or go deeper until you find the layer that isn't common knowledge.

---

## What Gets Cut

**Generic positivity:** "Turmeric has many health benefits." Cut.
**Unverified numbers:** "Humans eat X pounds of spices per year." Verify or cut.
**Standalone curiosities:** Facts with no mechanism and no story. Cut.
**Overclaimed science:** "Studies show X cures Y." Check if the study was on rats, was small-scale, or has been challenged. Flag it.
**Cultural appropriation of facts:** "Ancient Indians knew X long before Western science." Only valid if the practice is documented and the connection to modern science is real — not retrofitted.

---

## Honest Limits Protocol

Every Masala Skill must include a section called **Honest Limits**. This section says:

- What we genuinely don't know about this topic
- Where the science is actively debated
- What claims have been overhyped in popular media
- What questions this topic raises that remain unanswered

A skill without an Honest Limits section is not trustworthy. Wonder that pretends to have all the answers is just noise.

---

## Quality Check Script

Before publishing any generated skill, run:

```bash
python3 scripts/quality_check.py examples/[topic]-skill/SKILL.md
```

The script checks:
1. Minimum fact count (≥3 wonder facts)
2. Mechanism presence (each fact has at least one "why" explanation)
3. Connection present (at least one cross-domain link)
4. Honest limits present
5. No bare numeric claims without citation markers
6. Sources section populated with ≥3 references

---

## A Note on Tone

Masala Skills are written in the second person or present tense, never in the detached third person of a textbook. The goal is to make the reader feel like they're being let in on a secret — not being lectured.

Bad: "Capsaicin is the compound in chili peppers that produces a burning sensation."
Good: "The burning in your mouth from chili isn't damage — it's a lie your nerves believe. Capsaicin doesn't destroy tissue; it just binds to the same pain receptors that respond to actual heat, convincing your brain you're on fire when you're completely fine."

The mechanism is the same. The second version makes you feel something.

---

*Full methodology. Nothing hidden. Build well.*
