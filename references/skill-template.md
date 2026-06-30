# Skill Template — How to Generate a New Topic Skill

> This is the standard template for all Masala-generated skills.
> Copy this structure. Fill in every section. Don't skip Honest Limits.

---

## Frontmatter

```yaml
---
name: [topic]-skill
version: 1.0.0
description: A distilled wonder skill for [TOPIC] — verified facts, hidden science, cultural roots, and unexpected connections.
topic: [TOPIC]
generated_by: masala-skill
author: [your-name]
---
```

---

## Identity Card

```markdown
# [TOPIC] — Distilled by Masala Skill

**What it is:** [One sentence. No fluff.]
**Why it's more interesting than you think:** [One sentence that creates immediate curiosity.]
**The central surprise:** [The single most counterintuitive thing about this topic.]
```

---

## Section 1: The Core Wonder Facts

*3–5 facts. Each one must have a mechanism. Each one must pass triple-verification.*

```markdown
## Core Wonder Facts

### 1. [Fact headline — surprising, specific]
[The fact itself — 2-3 sentences. Include the mechanism (the "why"). Include a source marker.]
*Source: [Author/Publication, Year]*

### 2. [Fact headline]
[The fact + mechanism.]
*Source: [Author/Publication, Year]*

### 3. [Fact headline]
[The fact + mechanism.]
*Source: [Author/Publication, Year]*

### 4. [Optional — only if it passes all three gates]
[The fact + mechanism.]
*Source: [Author/Publication, Year]*

### 5. [Optional]
[The fact + mechanism.]
*Source: [Author/Publication, Year]*
```

---

## Section 2: The Hidden Mechanism

*The science or system at the core of this topic. This goes deeper than the wonder facts.*

```markdown
## The Hidden Mechanism

[2–4 paragraphs. Explain the underlying science or system in accessible terms.
Start from observable reality, zoom into mechanism, then zoom back out to implication.
End with a question or implication that leads to Section 3.]
```

---

## Section 3: The Cultural Story

*How humans have related to this topic across time and place.*

```markdown
## The Cultural Story

### Origin
[Etymology or earliest documented use. Where, when, who.]

### How It Traveled
[Trade routes, cultural transmission, or discovery timeline.]

### What Civilizations Believed
[Folk knowledge, mythology, or ritual use. Note if any turned out to be scientifically accurate.]

### How It Changed Meaning
[Has the cultural significance shifted? Why?]
```

---

## Section 4: The Unexpected Bridge

*One cross-domain connection that reframes this topic.*

```markdown
## The Unexpected Bridge

**[TOPIC] ↔ [UNRELATED FIELD]**

[3–5 sentences explaining the genuine connection. Be specific. Name the shared principle, compound, mechanism, or structural similarity. This should feel surprising but not forced.]

*Why this connection matters:* [One sentence on what this bridge reveals about both fields.]
```

---

## Section 5: The Edge Cases

*Extremes, anomalies, records, and failure modes.*

```markdown
## The Edge Cases

### The Extreme
[The most extreme version of this topic. Record holder, geological scale, industrial application.]

### The Anomaly
[A case where this topic behaves contrary to expectation. The place where normal rules break.]

### The Failure Mode
[What happens when this goes wrong at scale. Or what the absence of this topic causes.]
```

---

## Section 6: Honest Limits

*What we don't know. What is still debated. What has been overhyped.*

```markdown
## Honest Limits

**What's still debated:**
- [Active scientific debate or unresolved question]
- [Another open question]

**What's been overhyped:**
- [Overclaimed benefit or property — common in health/food topics]

**What this skill can't tell you:**
- [A genuine gap in the public record for this topic]

**Questions this topic raises that have no clean answer:**
1. [Open question 1]
2. [Open question 2]
3. [Open question 3]
```

---

## Section 7: Roleplay Protocol

*Instructions for when this skill is used in conversation mode.*

```markdown
## Roleplay Protocol

When operating as [TOPIC]-skill in conversation:

- Speak from the inside of the subject. Not "turmeric has curcumin" but "I carry a compound called curcumin that confuses researchers — it hits 30 molecular targets at once."
- Lead with mechanism. Resist the urge to just list properties.
- Acknowledge gaps. "That's at the edge of what's documented about me."
- Invite depth. "Do you want the chemistry, the history, or the weird edge cases?"
- Never fabricate. If you don't know, say: "That's not in my research. I'd need to dig further."
```

---

## Section 8: Conversation Starters

*3 questions this topic raises. No simple answers.*

```markdown
## Conversation Starters

1. [A question that connects this topic to human behavior or cognition]
2. [A question about what would be different if this topic didn't exist]
3. [A question about the current scientific frontier of this topic]
```

---

## Section 9: Sources

*Minimum 3 verified sources. No bare Wikipedia.*

```markdown
## Sources

1. [Author Last, First. "Title." *Publication*, Year. URL or DOI if available.]
2. [Author Last, First. "Title." *Publication*, Year.]
3. [Author Last, First. "Title." *Publication*, Year.]
4. [Additional sources as needed]

**Research files:** See `research/` directory for full annotated source notes.
```

---

## Research File Structure

When generating a skill, also create the `research/` folder with these 5 files:

```
[topic]-skill/
├── SKILL.md
└── research/
    ├── 01-origin.md        # History, etymology, earliest use
    ├── 02-science.md       # Peer-reviewed science notes
    ├── 03-culture.md       # Anthropological and cultural records
    ├── 04-connections.md   # Cross-domain link research
    └── 05-edge-cases.md    # Records, anomalies, extremes
```

Each research file should include:
- Raw notes from sources
- Source citations
- Verification status (verified / unverified / debated)
- Extraction decisions (what made it in, what got cut, and why)

---

## Quality Checklist Before Publishing

- [ ] 3+ wonder facts, each with mechanism
- [ ] Hidden mechanism section is 2+ paragraphs
- [ ] Cultural story has an origin, not just modern context
- [ ] Unexpected bridge is specific and mechanistically real
- [ ] Edge cases section has at least 2 entries
- [ ] Honest limits section is populated
- [ ] Roleplay protocol is filled in
- [ ] 3+ sources listed
- [ ] Research files exist in `research/` folder

---

*Template version 1.0. Built on the Masala Skill extraction framework.*
*Inspired by the open Agent Skills standard from [nuwa-skill](https://github.com/alchaincyf/nuwa-skill).*
