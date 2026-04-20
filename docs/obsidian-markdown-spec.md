---
title: Obsidian Markdown Reference
purpose: Pre-work reference for the Saturday session on issue #12 (receipt format spec). Reference material, not a decision document.
status: open-decisions
session: 2026-04-18 2-5 PM
related: [issue/12, issue/34]
preferences-version: v1.70 (2026-04-12)
---

# Obsidian Markdown Reference

Reference material for the Saturday April 18, 2026 session on the receipt format spec (issue #12). Every question this doc surfaces about receipts themselves is marked **open - Saturday decision**. The purpose of this doc is to give everyone at the table the same vocabulary for what Obsidian's native conventions actually are - not to pre-commit to any of them.

The callouts in this doc are written in Obsidian syntax (`> [!type]`) to demonstrate the convention inline. On GitHub's web UI these render as plain blockquotes with the type identifier visible as literal text. That degradation is itself the point - see [Section 8: Rendering Compatibility Matrix](#section-8-rendering-compatibility-matrix).

---

## Section 1: Callouts

Callouts are blockquotes with a type identifier on the first line. Syntax:

```markdown
> [!info] Here's a callout title
> Here's a callout block.
> It supports **Markdown**, [[Wikilinks]], and ![[embeds]].
```

### Syntax variants

| Form | Meaning |
|------|---------|
| `> [!type]` | Default title (type in title case), always expanded |
| `> [!type] Custom title` | Custom title text, always expanded |
| `> [!type]+` | Foldable, expanded by default |
| `> [!type]- Collapsed title` | Foldable, collapsed by default |
| `> [!type] Title-only` | Title only, no body |

The type identifier is **case-insensitive**. An **unrecognized type defaults to the `note` type** unless a CSS snippet defines a custom `[data-callout="..."]` override.

### Native callout types and aliases

| Type | Aliases |
|------|---------|
| `note` | - |
| `abstract` | `summary`, `tldr` |
| `info` | - |
| `todo` | - |
| `tip` | `hint`, `important` |
| `success` | `check`, `done` |
| `question` | `help`, `faq` |
| `warning` | `caution`, `attention` |
| `failure` | `fail`, `missing` |
| `danger` | `error` |
| `bug` | - |
| `example` | - |
| `quote` | `cite` |

Source: [obsidian.md/help/callouts](https://obsidian.md/help/callouts).

### Nested callouts

Callouts nest by stacking blockquote markers:

```markdown
> [!question] Can callouts be nested?
> > [!todo] Yes, they can.
> > > [!example] You can even use multiple layers of nesting.
```

### Cross-environment behavior

In any non-Obsidian renderer, the callout degrades to a blockquote with the bracketed type identifier visible as literal text on the first line. GitHub's web UI has its own callout syntax with partial overlap (`[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]` in uppercase), but the other Obsidian types fall through to blockquotes there.

> [!note] Dogfooding note
> This block is an Obsidian `[!note]` callout. In Obsidian it renders with a blue info icon; on GitHub it renders as a blockquote with the text `[!note]` still visible on the first line.

---

## Section 2: YAML Frontmatter (Properties)

Properties are YAML metadata at the top of a note, delimited by triple-dash lines. The opening `---` must be on the first line - no preceding content, not even a blank line.

```yaml
---
tags:
  - receipt
  - session
aliases:
  - 2026-04-12 afternoon
created: 2026-04-12
favorite: true
---
```

### Data types

Obsidian supports seven property types:

| Type | YAML form | Rendered as |
|------|-----------|-------------|
| Text | `name: value` | Single-line text input |
| List | `name:\n  - a\n  - b` | Multi-value list |
| Number | `year: 1977` | Numeric input |
| Checkbox | `favorite: true` | Toggle |
| Date | `date: 2026-04-12` | Date picker |
| Date & time | `time: 2026-04-12T14:00:00` | Datetime picker |
| Tags | `tags:\n  - a` | Special list, exclusive to the `tags` property |

A property's type is global to the vault: once `tags` is a Tags property, every note's `tags` key is handled that way.

### Default (reserved) property names

| Property | Type | Purpose |
|----------|------|---------|
| `tags` | Tags | See [Section 4](#section-4-tags) |
| `aliases` | List | Alternative names for the note |
| `cssclasses` | List | Apply custom CSS snippet classes |

### Publish-only default properties

| Property | Purpose |
|----------|---------|
| `publish` | Include/exclude from Obsidian Publish |
| `permalink` | Custom URL path |
| `description` | Used for social-media link previews |
| `image`, `cover` | Social-media preview image |

### Custom properties

Any name outside the reserved set is a custom property. It appears in the Properties view with whatever type is assigned. Internal links inside text/list properties must be quoted: `link: "[[Receipt 2026-04-12]]"`.

### Not supported in Properties

- **Nested properties** (YAML mappings inside properties)
- **Markdown formatting inside property values** (intentional - properties are atomic)
- **Bulk editing** across notes from the Properties view alone

Source: [obsidian.md/help/properties](https://obsidian.md/help/properties).

---

## Section 3: Wikilinks and Embeds

### Internal link syntax

| Form | Meaning |
|------|---------|
| `[[Note name]]` | Link to a note by name |
| `[[Note name\|alias]]` | Link with custom display text |
| `[[Note name#Heading]]` | Link to a heading |
| `[[Note name#Heading#Subheading]]` | Link to a nested heading |
| `[[Note name#^block-id]]` | Link to a specific block |
| `[[##heading text]]` | Vault-wide heading search |
| `[[^^block text]]` | Vault-wide block search |

Obsidian also supports Markdown-format links: `[Display](Note%20name.md)`. They resolve identically.

### Resolution rules

- **Case-insensitive** for note names
- **Shortest path when unique** - `[[Daily]]` resolves if only one `Daily.md` exists anywhere in the vault; folder disambiguation is needed only on collision
- **Avoid these characters in filenames**: `# | ^ : %% [[ ]]`

### Backlinks

Obsidian indexes every wikilink automatically. The Backlinks panel for a note shows:

- **Linked mentions** - other notes that contain a `[[Note name]]` pointing here
- **Unlinked mentions** - other notes that contain the literal text of this note's name but without wiki brackets

Both populate on save without manual tagging.

### Embeds

Prefix any link with `!` to embed the target inline instead of linking:

| Form | Result |
|------|--------|
| `![[Note name]]` | Embed the entire note |
| `![[Note name#Heading]]` | Embed a heading's section |
| `![[Note name#^block-id]]` | Embed a single block |
| `![[image.png]]` | Embed an attachment (image, PDF, audio, video) |

### Block references

A block ID is `^id` appended to a paragraph. The ID must contain only Latin letters, numbers, and dashes.

```markdown
"You do not rise to the level of your goals. You fall to the level of your systems." - James Clear ^quote-of-the-day
```

Link with `[[Note#^quote-of-the-day]]` or embed with `![[Note#^quote-of-the-day]]`.

For **structured blocks** (lists, quotes, callouts, tables), the ID goes on its own line with blank lines above and below.

> [!warning] Block references are Obsidian-specific
> From the official docs: "Links containing block references won't work outside of Obsidian." Block IDs pass through other renderers as the literal string `^quote-of-the-day`.

Source: [obsidian.md/help/links](https://obsidian.md/help/links).

---

## Section 4: Tags

### Inline tags

Prefix any keyword with `#` in the body of a note: `#receipt`, `#session/calibration`. Tags are **case-insensitive**; the first-created casing is what the Tags view displays.

### Frontmatter tags

Tags in YAML must be a list, without the `#` prefix:

```yaml
---
tags:
  - recipe
  - cooking
---
```

### Nested tags

Use forward slash: `#inbox/to-read`, `#inbox/processing`. Searching for `tag:inbox` matches both the parent and every nested child. The Tags view shows nested tags under their parent.

### Allowed characters

Alphabetical letters, numbers, underscore (`_`), hyphen (`-`), forward slash (`/`) for nesting, and commonly-accepted Unicode including emoji.

A tag **must contain at least one non-numerical character** - `#1984` is invalid, `#y1984` is valid. Tags cannot contain blank spaces; use `#camelCase`, `#PascalCase`, `#snake_case`, or `#kebab-case`.

### Shared namespace

Inline `#tag` and frontmatter `tags:` list entries share a single namespace. `#receipt` typed in the body and `receipt` added to the `tags` property both aggregate into the same count in the Tags pane.

Source: [obsidian.md/help/tags](https://obsidian.md/help/tags).

---

## Section 5: Block References

See [Section 3: Wikilinks and Embeds § Block references](#block-references) for full detail. Summary for quick reference:

- **Create**: append `^block-id` to the end of a paragraph (preceded by a space). Characters allowed: Latin letters, numbers, dashes.
- **Link**: `[[Note name#^block-id]]`
- **Embed**: `![[Note name#^block-id]]`
- **Structured blocks** (lists, quotes, callouts, tables): place the `^block-id` on its own line with blank lines above and below.
- **Limitation**: You cannot link to a specific part of a quotation, callout, or table - only to the block as a whole.
- **Interoperability**: Block references do not render outside Obsidian.

---

## Section 6: Dataview Plugin (Community, Not Core)

> [!warning] Dataview is a community plugin
> Dataview is not part of Obsidian core. Queries only render when the plugin is installed and enabled. In every other environment (GitHub, CommonMark, VS Code preview, raw `cat`) a Dataview query renders as a literal fenced code block.

### Query types

Dataview provides four query kinds:

```dataview
LIST FROM #receipt
WHERE contains(audience, "third-party")
SORT file.ctime DESC
```

```dataview
TABLE speaker, audience, file.ctime AS "Recorded"
FROM #receipt
WHERE session = "2026-04-12"
```

```dataview
TASK FROM "inbox"
WHERE !completed
```

`DATAVIEW`, `TABLE`, `LIST`, `TASK`, and `CALENDAR` are the five top-level forms.

### Frontmatter field access

Dataview reads every property from YAML frontmatter directly. `WHERE favorite = true`, `WHERE created > date(2026-04-01)`, and so on.

### Inline fields

Dataview also parses `key:: value` anywhere in a note body:

```markdown
Audience:: Claude (interior processing)
Speaker:: User
```

These behave like frontmatter properties inside queries but render as text in the rendered markdown.

Source: [blacksmithgu.github.io/obsidian-dataview](https://blacksmithgu.github.io/obsidian-dataview/).

---

## Section 7: File and Folder Conventions

### Vault structure

A vault is any folder on disk. There is no prescribed layout. Subfolders are optional and used for organization only - link resolution is path-agnostic when a filename is unique.

### Attachments

Obsidian defaults to storing attachments in a single vault-root folder (configurable: same folder as the note, specified subfolder, or folder adjacent to the note). Pasted images are saved automatically with a timestamped filename. Any attachment can be embedded with `![[filename.ext]]`.

### Filename rules

- Obsidian respects the host filesystem's filename rules (Windows, macOS, Linux each differ).
- For cross-device sync, use the narrowest-common subset: avoid `< > : " / \ | ? *`.
- **Obsidian-specific avoid-list**: `# | ^ : %% [[ ]]` - these confuse the link parser even if the filesystem accepts them.

### Graph view

The graph view is a force-directed rendering of the link index. Nodes = files (markdown notes and optionally attachments). Edges = wikilinks and embeds. Unlinked mentions do not produce edges. Folder membership does not produce edges; only explicit links do.

Source: [obsidian.md/help/folders-files](https://obsidian.md/help/folders-files).

---

## Section 8: Rendering Compatibility Matrix

How each Obsidian convention degrades across environments.

| Feature | Obsidian | GitHub web UI | CommonMark | VS Code preview | `cat` raw |
|---------|----------|---------------|------------|-----------------|-----------|
| Callouts (`> [!type]`) | native render | partial native (5 overlapping types, uppercase) / graceful fallback (blockquote) | graceful fallback (blockquote) | graceful fallback (blockquote) | raw syntax |
| YAML frontmatter | native render (Properties panel) | native render (table) | raw syntax (may be parsed as horizontal rule + text) | raw syntax (extensions available) | raw syntax |
| Wikilinks (`[[Note]]`) | native render | raw syntax | raw syntax | raw syntax | raw syntax |
| Embeds (`![[Note]]`) | native render | broken link (interpreted as image with bracketed alt, no src) | broken link | broken link | raw syntax |
| Tags inline (`#tag`) | native render (indexed) | ambiguous - renders as heading if line-initial, else plain text | same as GitHub | same as GitHub | raw syntax |
| Tags frontmatter (`tags:`) | native render (indexed) | native render (part of frontmatter table) | raw syntax | raw syntax | raw syntax |
| Block references (`[[Note#^id]]`) | native render | raw syntax | raw syntax | raw syntax | raw syntax |
| Dataview queries | native render (plugin required) | raw fenced code block | raw fenced code block | raw fenced code block | raw syntax |

Legend:

- **native render** - the environment renders the feature as intended
- **graceful fallback** - renders readably as a related standard markdown construct
- **raw syntax** - appears verbatim as text, not interpreted
- **broken link** - parser attempts to resolve and fails or produces nothing

---

## Applied to dialed-in

V2 storage format committed to Obsidian (preferences v1.70, April 12, 2026). The Saturday April 18 session (issue #12) will decide the following. **Nothing in this document is a decision on any of them - each is listed here only so the session can reference the relevant spec section.**

### Open questions for the Saturday session

- **Callout types for receipts** - open - Saturday decision. Section 1 lists the 13 native types and their aliases. Unsupported types fall back to `note`. Custom types require a CSS snippet.
- **Speaker / audience encoding** - open - Saturday decision. Candidates surfaced by this spec include frontmatter properties (Section 2), inline Dataview fields (Section 6), and in-callout conventions (Section 1). Tradeoffs differ on queryability, non-Obsidian rendering, and human ergonomics.
- **Filename convention for receipt files** - open - Saturday decision. Section 7 lists Obsidian's avoid-list (`# | ^ : %% [[ ]]`). Section 3 notes that link resolution is case-insensitive and path-agnostic when filenames are unique.
- **Scope boundary between preferences monolith and vault nodes** - open - Saturday decision. Nothing in this doc prescribes what lives in the monolith versus what gets peeled off into discrete notes. The relevant capacities the session will weigh: backlinks (Section 3), block references (Section 5), tags (Section 4), and Dataview queries (Section 6, community plugin).

### Related artifacts

- Issue [#12](https://github.com/amslezak/dialed-in/issues/12) - receipt format spec
- Issue [#34](https://github.com/amslezak/dialed-in/issues/34) - Obsidian-compatible markdown storage for graph-based V2
- `docs/workflow-current-state.md` - current extraction workflow and friction points
