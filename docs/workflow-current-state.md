# Current Extraction Workflow

The extraction workflow - the process of turning a conversation into preferences updates - is the load-bearing mechanism of the entire methodology. It currently works well at the creator's skill level but has never been documented end-to-end with friction points explicitly named. Without this documentation, we can't design the simplified version ([#12](https://github.com/amslezak/dialed-in/issues/12)), and new users have no visibility into what the "full" process looks like versus what they'd actually do.

---

## Step 1: Conversation happens (Claude.ai chat)

User has a conversation with Claude that has their preferences loaded via Settings > Profile. At some point during or after the conversation, the user makes a judgment call: "this session produced something worth extracting." Current signal mechanism: starring the conversation in Claude.ai as a "ready for harvest" flag.

**Friction point:** This is a learned skill. Knowing what "moved" versus what merely "confirmed" is the extraction criteria heuristic. New users don't have this filter yet. They'll either extract everything (noise) or nothing (decay).

## Step 2: Open the extraction project (separate Claude.ai Project)

User opens a separate Claude.ai Project that contains the extraction instructions. The Project has the current preferences file uploaded as a project file. User runs the extraction instructions against the conversation transcript.

**Friction points:**
- Context switch from conversation to a separate project
- The instructions live in a different substrate than the conversation
- The preferences file in the project may be stale if the user forgot to update it after the last extraction
- Transcripts must be manually copied or referenced - no automatic handoff
- Transcript quality varies: no speaker labels means the system can't distinguish user voice from Claude's voice from third-party transcript content (meetings, retros, etc.)

## Step 3: Review and apply extraction output

the extraction project produces a surgical diff - proposed changes with anchors showing where each change lands in the preferences. User reviews the proposed changes (guided mode) or accepts with minimal review (trust-the-system mode). User hits "apply" which produces the complete updated preferences document.

**Friction point:** The "apply" step produces clean output, but it's a full document that must be manually copied.

## Step 4: Copy output to preferences (Settings > Profile)

User copies the full updated preferences document. User navigates to Settings > Profile in Claude.ai. User pastes the updated preferences, replacing the previous version.

**Friction points:**
- Manual copy-paste every single time
- No version tracking in Settings - previous version is overwritten
- No confirmation that the paste was complete (truncation risk on large documents)
- Intra-substrate sync gap: the project file and the Settings preferences are now out of sync until the user also updates the project file
- Mobile: this step is nearly impossible on phone - can't Command-A to copy full conversation output

## Step 5: Update Project file (if user remembers)

User should also upload the new preferences file to the Project so the next extraction runs against the current base. This step is frequently forgotten, leading to drift between the project's copy and the live copy.

**Friction point:** Two copies of the same document that must be manually kept in sync. Classic distributed systems problem with no automation.

---

## Friction Summary

| Step | Action | Friction Type | Severity for New Users | Audience |
|------|--------|--------------|----------------------|----------|
| 1 | Decide to extract | Judgment call (learned skill) | High - they don't know what "moved" means yet | Creator-level |
| 2 | Open separate project | Context switch | Medium - extra clicks, but doable | New-user viable |
| 2b | Ensure preferences file is current | Manual sync | High - stale base = regression risk | Creator-level |
| 2c | Get transcript into project context | Manual copy or reference | Medium - adds time | New-user viable |
| 3 | Review extraction output | Cognitive load | Low for guided mode, but time-consuming | New-user viable |
| 4 | Copy-paste to Settings | Mechanical tax | High - tedious, error-prone, impossible on mobile | New-user viable |
| 5 | Update project file | Manual sync (again) | High - most users will forget, causing drift | Creator-level |

Steps marked **creator-level** require learned judgment or system awareness that new users won't have on day one. Steps marked **new-user viable** are mechanical - annoying, but anyone can do them with instructions. The design goal for [#12](https://github.com/amslezak/dialed-in/issues/12) is to reduce creator-level steps to zero and minimize the mechanical tax on the rest.

---

## Design Response

Every friction point above maps to a platform gap or a design opportunity. Issue [#12 - In-conversation extraction](https://github.com/amslezak/dialed-in/issues/12) is the design response: a simplified flow that eliminates the context switch (steps 2-2c), automates the sync (step 5), and reduces the judgment call (step 1) to something a new user can learn in their first session. The goal isn't to remove friction entirely - some friction is signal. The goal is to move the load-bearing judgment into the conversation itself, where the context already lives.
