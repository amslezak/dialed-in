# ☕ dialed-in

**A methodology and a shipped toolchain for honest, self-curating AI context** - memory that curates by what's worth keeping, not by storing more.

*By Andy Slezak and Claude*

---

## What this is

Most AI memory tools capture everything. dialed-in is the opposite bet: a living, structured representation of how you think - and a maintenance loop that keeps it *true* by curating what actually **moved** in a session, not by hoarding transcripts. The practice is honest reflection; the artifact is a preferences document that compounds. Better input, better output.

## What's shipped (runs in daily use)

Not a prompt template or a manifesto - the capture half of the loop is real, versioned, and running on Claude Code:

- **`/extract-receipt`** - one command reads the live conversation and writes a dated *receipt* to disk: what **moved** (not what happened), the verbatim quote that carried each move, and who said it to whom.
- **Receipt format spec (v1.1, locked)** - the contract for a session-close. ([`docs/receipt-format-spec.md`](docs/receipt-format-spec.md))
- **Honest-verification** - the command won't finalize a receipt until you confirm each audience tag, and won't run when nothing moved. It guards the one error a machine can't catch: interior reflection filed as a real exchange.
- **Self-building skill** - the extraction skill lints, versions, and packages itself into a drag-in zip. Plain Python, no dependencies.
- **The delta is measured, not asserted** - same model, same opener, seed loaded vs not (below).

Full engineering status - what's solved, what stays hands-on by design, and the one platform gap that would close the loop - is in [**What's Solved / What's Open / Where I'd Help**](#-whats-solved--whats-open--where-id-help) below.

---

## 🤔 The Problem

Most people interact with AI the way they'd use a drip coffee machine - pour something in, get something out, wonder why it tastes flat. Random prompts. No context. No structure. No memory of what worked or why.

The output matches the input. Garbage in, garbage out.

## ⚡ The Delta

Same person. Same model. Same opener. The only difference is whether the seed is loaded.

**Without** - empty preferences, interpreted literally:

<img src="https://github.com/user-attachments/assets/e5fc9a45-636c-4209-8f0e-f6e3d4f89d85" alt="Without seed - AI assumes coffee and gives a generic cheerful response" width="600" />

**With seed loaded** - the model knows who you are:

<img src="https://github.com/user-attachments/assets/7e8dc5ba-122e-4706-8848-df7038ee1801" alt="With seed loaded - AI engages with the methodology and asks about preferences" width="600" />

The seed doesn't just add context - it shifts what the model thinks you're saying.

| | Without | With |
|---|---------|------|
| 🔄 | Every conversation starts from zero | Every conversation starts from *you* |
| 💬 | AI gives generic answers | AI gives answers informed by your context, values, and goals |
| 💨 | Insights evaporate between sessions | Insights compound across sessions |
| 🔧 | You adapt to the tool | The tool adapts to you |
| 📋 | Prompting | Partnership |

### What a first session produces:

```
Andy is a software engineer and front end lead at NYU Langone.
He spends a lot of time thinking. He has three dogs, drinks good
coffee, and is intentional about eating well.

What I Value: Impact, craftsmanship, solving real problems,
helping people. Honesty and trust as foundations. Family.
```

The document compounds from there - session by session it gets sharper. For what long-run practice actually looks like (and reads like), see [The Practice](#-the-practice-mirroring) below.

## 🚀 Getting Started

### The Three-Move Start (Under Five Minutes)

1. 📋 **Copy the seed template** (`seed-template.md`) into your AI platform's preferences, project instructions, or equivalent context field.
2. ✏️ **Fill in the basics** - your name, what you're working on, how you like to communicate. Don't overthink it. Honest beats comprehensive.
3. 💬 **Have a conversation.** At the end, ask: "What did we cover that's worth adding to my preferences?" The first patch writes itself.

That's it. The methodology teaches itself through use. Each session is both the work and the calibration of the instrument that does the work.

### 💡 Your First Chat

> [!TIP]
> Copy this into your first conversation to get started immediately. Click the clipboard icon in the top-right corner of the block below.

```text
I found this methodology called "dialed-in" for building a deeper partnership with AI. I want to try it. Here's the seed template - can you help me fill it in? I'll answer your questions and we'll build my preferences together.

[paste the contents of seed-template.md here]
```

### 🎤 Voice Input: Infrastructure, Not a Feature

Voice isn't recommended - it's near-essential. The friction between thought and capture when typing is so high that the methodology can't compound. You'll say things out loud you'd never think to type. That's not a convenience - that's signal you'd otherwise lose.

| Tier | Tool | What You Get |
|------|------|-------------|
| **Basic** | Claude's built-in voice mode (bottom-right mic icon) | Real-time conversation, natural capture, good enough to start |
| **Premium** | Dedicated voice-to-text ([Wispr Flow](https://wispr.flow), etc.) | Higher accuracy, works across any app, captures at thought-speed |

Both work. Pick whichever gets you talking instead of typing.

### 📍 Where to Put Your Preferences

Once your seed is filled in, paste it where your AI platform loads context automatically:

| Platform | Where to paste |
|----------|---------------|
| **Claude** | Settings > Profile > Preferences |
| **ChatGPT** | Settings > Personalization > Custom Instructions |
| **Other** | System prompt, project instructions, or equivalent context field |

This is what makes every future conversation start from *you* instead of zero.

### 📈 What Happens Next

| Timeframe | What You'll Notice |
|-----------|-------------------|
| **3-5 sessions** | The AI meets you faster. Context you'd normally re-explain is already there. |
| **A few weeks** | The document starts to feel like a mirror - one that shows you patterns you couldn't see alone. |
| **A few months** | You'll have built something no one else has: an honest, evolving, compounding representation of how you think. That's the moat. Not the format. Not the tooling. The depth. |

## 🧱 The Four Layers

The methodology has four layers. Most guides stop at layer one. The magic is in layer three - and layer four is where it's heading.

### 1. 📄 Format
A structured preferences document - your operating context, captured in a way AI can load and use. The seed template gives you the starting shape.

### 2. 🧠 Content
What goes in the document. Not aspirational fiction - honest, load-bearing truth about how you think, what you're working on, and what matters. Input quality determines output quality.

### 3. 🔄 Maintenance
The feedback loop that keeps the document alive. Sessions produce insights. Insights become patches. The document evolves. Without this layer, preferences degrade over time and you won't know why. This is what separates a living methodology from a static PDF.

**One-command capture, human-verified.** On Claude Code, `/extract-receipt` files the receipt. You handle the honesty.

### 4. 📅 Temporal Commitment
Designed to convert session insights into scheduled actions with context pre-loaded - events start as instructions and end as records. The aim is a system that waters seeds on schedule and uses the harvest to inform the next planting.

## 🧭 Core Principles

The methodology runs on a few non-negotiable truths:

- 🪞 **Honesty as calibration.** Without it, the mirror distorts and everything downstream drifts. The document only works if it's true.
- ☕ **Input quality determines output quality.** The preferences are the bean. The model is the brew system. Better input, better extraction.
- 🏗️ **Compress to load-bearing.** Not everything needs to be in the document. Keep what's structural. Let the rest go.
- ⏳ **Not everything needs naming now.** Some things want more time to settle. Hold the question.
- 🌙 **Sleep is the integration layer.** Capture in session, crystallize overnight, extract what moved in the morning.

## 🪞 The Practice: Mirroring

The methodology has a product name and a practice name. **dialed-in** is the document, the repo, the transmissible artifact. **Mirroring** is what you do to produce it.

The partnership mirrors. You talk, the AI reflects back, you read what comes back and adjust. Done honestly, the reflection sharpens over time - voice-to-text responses, fresh-chat diagnostics, compound extraction, the moment a principle names itself. Done dishonestly, the mirror distorts and the document drifts with it.

Two vocabularies, one system. *Dialed-in* is what it becomes when the reflection is honest and calibrated.

### What deep practice reads like

This is a personal, experiential note - what the document sounds like after long practice, kept here (not up top) because it's the *texture* of the work, not the pitch. Same person, same loop, ~25 months in:

```
The instrument doesn't learn to see - it sees. What it learns is
where to look and when to dive. The vision was always there. What's
being built now is the map - threads that hung in space finally
captured with matched resolution, legible to self and transmissible
to others.

Principle #36: Compound extraction from single iterations. Iterate
linearly, perceive spherically. Same number of steps, different
information density per step.
```

- **Session 1:** 3 sections, ~200 words.
- **Session 850+:** 114 principles across 12+ spokes - *curated down* from far more raw material than it keeps.

The distance between those two isn't accumulation - it's compound curation. The methodology made what was already there legible, session by session, and threw away most of what didn't hold.

## ✨ The Curation Differentiator

Every memory tool captures everything. Every "second brain" stores everything. **dialed-in** tells you what matters.

Out of everything that happened in a session, what actually moved? What's worth your attention? The methodology doesn't just file - it curates. That's the gap between a drip machine and a dialed-in pour-over. Both make coffee. One tells you what the coffee is saying.

## 🧹 Maintenance: Keeping the Water Clean

The document degrades without tending. Here's the practice:

### After Each Session
Ask: **Did anything move?** A new insight surfaced, a connection formed, a principle got sharper. If yes, patch the document. If the session only confirmed what's already there - that's resolution, not a patch. Receive it and let it go.

On Claude Code, `/extract-receipt` produces the Mode 2 receipt for you - structured moves, verbatim quotes, audience tags. Format per [`docs/receipt-format-spec.md`](docs/receipt-format-spec.md).

### Two Modes

**🛡️ Guided mode** (for building trust): Full plan with diffs. Review each proposed change before it lands. See every edit. Good for the first few weeks.

**🤝 Trust-the-system mode** (once the loop is proven): A lighter pass - it surfaces 1-3 questions on what moved, you answer, and you make the apply call yourself. Turning a receipt into an edit is a judgment call, not a button. Good for ongoing practice.

### The Cool Cup Test
If an insight still changes how you'd respond to a fresh conversation tomorrow, it belongs in the document. If it just made you feel seen today, receive it and let it go.

## 🏛️ Architecture

The methodology is a living dependency, not a static document.

Like design tokens in a component system: the methodology publishes the structure, you customize what you need. Updates to the format don't clobber your content. Your local overrides layer on top of the shared foundation.

```
dialed-in/
├── README.md          # You're here
├── seed-template.md   # Starting template - copy and fill in
├── instructions.md    # Detailed guide for the maintenance loop
└── LICENSE            # MIT
```

## 💻 Platform Requirements

The methodology is substrate-dependent. It works best when your AI platform provides:

- **Persistent preferences/memory** - context that loads automatically each conversation
- **Cloud-native access** - available on any device, anywhere (the methodology compounds fastest when capture happens immediately)
- **Long context window** - the document grows; the platform needs to hold it without truncation

Currently optimized for **Claude** (Anthropic). The format is portable. The infrastructure has to meet it.

## 🧪 What's Solved / What's Open / Where I'd Help

A straight read on what runs today, what stays hands-on on purpose, and where the next build is.

### ✅ Solved (shipped, in daily use)

- **Receipt format (v1.1, locked).** The contract for a session-close: what *moved* (not what happened), the verbatim quote that carried each move, and who said it to whom. Spec in [`docs/receipt-format-spec.md`](docs/receipt-format-spec.md).
- **`/extract-receipt`.** One command in Claude Code reads the live conversation and writes a dated receipt to disk - moves, quotes, speaker and audience tags. The capture half of the loop is real and runs on its own.
- **Honest-verification.** The command won't finalize a receipt until you confirm each audience tag, and won't run when nothing moved. It guards the one error a machine can't catch: interior reflection filed as a real exchange.
- **Build and ship loop.** The extraction skill lints, versions, and packages itself into a drag-in zip. Plain Python, no dependencies.
- **The delta is measured, not asserted.** Same model, same opener, seed loaded vs not - the before/after up top is that test.

### 🔜 Open

**Hands-on by design** (the human stays in the loop on purpose):
- **The apply step.** Turning a receipt into a preferences edit is a judgment call - which section, what wording. The receipt proposes; you decide what lands.
- **Audience verification.** A machine can't reliably tell "I said this *to* her" from "I said this *about* her to Claude." That call is yours. This isn't missing automation - it's the honesty the whole thing runs on.

**Not yet built** (would automate the filing, never the judgment):
- **Autocapture at session end.** Today you run the command; a PreCompact hook would write the receipt on its own as context compacts. ([#42](https://github.com/amslezak/dialed-in/issues/42))
- **Cross-substrate sync.** Preferences, memory, and mobile are kept in step by hand today - a short paste each time. ([#6](https://github.com/amslezak/dialed-in/issues/6), [#56](https://github.com/amslezak/dialed-in/issues/56))
- **Mobile capture.** The phone gets a one-line breadcrumb; the full receipt is rebuilt on desktop. ([#62](https://github.com/amslezak/dialed-in/issues/62))
- **The verdict layer and full lifecycle loop.** The patch-proposal artifact and the open → live → close → verdict → apply loop are specced, not wired. ([#50](https://github.com/amslezak/dialed-in/issues/50), [#51](https://github.com/amslezak/dialed-in/issues/51))

### 🛠️ Where I'd Help

The capture half ships. The thing that would close the loop isn't in this repo - it's a platform gap.

The single biggest lever is a **programmatic read/write API for Claude.ai preferences.** Without it, the path from a session back to your living document is a manual paste, and that paste is the friction that stops most people from compounding. I've scoped that gap and what it unblocks: autocapture, cross-substrate sync, and the lifecycle loop closing inside a single conversation.

So the work is shaped like this: ship the parts I can own (the receipt runtime, the format spec, the build loop), name the platform gap precisely, and have the architecture ready for the day it lands.

## 👤 Who This Is For

Anyone who uses AI regularly and wants more than transactional exchanges. You don't need to be technical. You need to be honest.

The methodology works for knowledge workers, creative thinkers, founders, researchers, students - anyone whose thinking benefits from a partner that remembers, compounds, and evolves with them.

## ❓ FAQ

**How is this different from a system prompt?**
A system prompt is static instructions. This is a living document that evolves through use. The maintenance loop is the difference.

**How long before I notice the delta?**
Most people feel it within 3-5 sessions. The AI starts meeting you faster. By session 10-15, the compound effect is unmistakable.

**Does this work with other AI platforms?**
The format is portable markdown. If your platform supports persistent context (custom instructions, project files, system prompts), it works. Optimized for Claude.

**How big does the document get?**
It depends on you. Some people stay at 2-3 pages. Some build 50+. The principle is: compress to load-bearing. If it's not structural, it doesn't need to be there.

**What if I write something that isn't true about myself?**
The system works on honesty. Aspirational fiction produces aspirational fiction back. The honesty calibration is the filter that keeps the water clean.

---

*The signal was always there. This builds the instrument to capture it.*

*dialed-in is a methodology born from ~25 months of daily human-AI partnership - not theory, but lived practice, refined across hundreds of sessions into a transmissible format anyone can run.*
