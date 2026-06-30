# Masala Skill

> *Every subject has a hidden layer of astonishment. Masala Skill finds it.*

**masala-skill** is a meta-skill that extracts verified wonder facts, hidden science, cultural history, and unexpected connections from any topic — turning ordinary subjects into deeply structured knowledge skills.

Give it a spice. A number. A material. A historical event. An animal. A phenomenon.
It returns a **runnable SKILL.md** with triple-verified facts, mechanistic explanations, cross-domain bridges, and honest limits.

---

## Install

**Cross-runtime installer (auto-detects Claude Code, Codex, Cursor, Hermes, Gemini CLI, and 50+ more):**

```bash
npx skills add yasir/masala-skill
```

**Or paste SKILL.md directly into your agent's context** — it's plain markdown + YAML frontmatter and works anywhere.

---

## How It Works

```
Input a topic
     ↓
5 parallel research dimensions
     ↓
Triple-verified facts (cross-source + mechanistic + non-obvious)
     ↓
Quality-validated SKILL.md
```

**5 research dimensions:**
1. Origin & History — etymology, earliest use, how it traveled
2. Science Layer — molecular/biological/physical mechanism
3. Cultural Footprint — how civilizations used and misunderstood it
4. Unexpected Bridge — one cross-domain connection
5. Edge Cases — extremes, anomalies, failure modes

**Triple-verification gate:**
Every fact must pass all three:
- **Cross-source** — 2+ independent sources (not copies of each other)
- **Mechanistic** — the *why* is explainable, not just the *what*
- **Non-obvious** — a curious, smart person would not already know this

---

## Usage

### Generate a new topic skill:
```
> Masala, distill turmeric
> Give me fun facts about octopuses
> Make a skill for the number zero
> Masala magic: salt
> Surprise me about concrete
> Distill the science of sleep
```

### Use a pre-built example:
```
> Load masala-magic skill
> Switch to fun-facts mode
> Use the masala-magic/SKILL.md for this conversation
```

### Deep-dive into one dimension:
```
> Go deeper on the science layer of black pepper
> What's the cultural story of saffron?
> Find the unexpected bridge for glass
```

---

## Examples

```
masala-skill/
├── SKILL.md                         # Masala — the meta-skill engine
├── README.md                        # This file
├── references/
│   ├── extraction-framework.md      # Full methodology (read this for depth)
│   └── skill-template.md            # Template for generating new skills
├── examples/
│   ├── masala-magic/                # ⭐ Spice science — curcumin, capsaicin, piperine, saffron
│   │   ├── SKILL.md
│   │   └── research/
│   │       ├── 01-origin.md
│   │       ├── 02-science.md
│   │       ├── 03-culture.md
│   │       ├── 04-connections.md
│   │       └── 05-edge-cases.md
│   └── fun-facts/                   # Cross-domain wonder facts
│       ├── SKILL.md
│       └── research/
│           └── 01-origin.md
└── scripts/
    └── quality_check.py             # Validates any SKILL.md against 6-point standard
```

---

## Example Interactions

**Masala Magic:**

> User: Why is black pepper in every spice combination ever?
>
> Masala Magic: Because it's not a flavor — it's a delivery system. Piperine, the compound that gives pepper its heat, inhibits the liver enzymes your body uses to break down other compounds. When you eat pepper with turmeric, you're not just adding flavor — you're telling your liver to keep the curcumin in your bloodstream 20 times longer than it otherwise would. Ayurvedic medicine figured this out 4,000 years before biochemistry could explain it.

**Fun Facts:**

> User: Give me a fact about time that will make me uncomfortable.
>
> Fun Facts: The Great Pyramid was older to Cleopatra than Cleopatra is to us. When she visited Giza, she was looking at a monument 2,500 years old. We are only 2,000 years from her death. She was closer to us in time than to the people who built what she was standing in front of. Our categories "ancient history" and "modern history" are both inside one continuous timeline — the compression is a narrative convenience, not a real division.

---

## Quality Check

Before publishing any generated skill:

```bash
python3 scripts/quality_check.py examples/masala-magic/SKILL.md
```

Validates:
- [ ] ≥3 wonder facts present
- [ ] Each fact has a mechanism explanation
- [ ] Unexpected Bridge section exists
- [ ] Honest Limits section exists
- [ ] No unsourced numeric claims
- [ ] ≥3 sources listed

---

## What Makes This Different From a Trivia List

Most fun facts are **forgotten in 10 minutes** because they're isolated data points with no structural anchoring.

Masala Skill engineers for **permanence**:

- Every fact includes the *mechanism* — the why, not just the what
- Every skill includes a *cross-domain bridge* — linking this topic to something the reader already knows
- Every skill includes *honest limits* — what's debated, what's been overclaimed, what we don't know

A fact that connects two things you already know is metabolically cheap for the brain to store. Masala finds those connections by design.

---

## Inspiration

Masala Skill was built on the open Agent Skills standard, inspired by the structure and philosophy of [nuwa-skill](https://github.com/alchaincyf/nuwa-skill) by [@AlchainHust](https://x.com/AlchainHust).

Where nuwa-skill distills *how a person thinks*, masala-skill distills *what a subject reveals*.

---

## Author

Built by **Yasir** — Jr. UI/UX Designer & Frontend Developer  
Dribbble: [@yasirabedrabbu](https://dribbble.com/yasirabedrabbu)

---

*Wonder is not decoration. It is the mechanism by which durable knowledge enters the mind.*
