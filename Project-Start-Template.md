# Project Start Template — [Project Name]

> A single doc to complete at the start of every project. It combines the requirements one-pager, scope
> boundaries, and design brief into one place so you can start designing without guessing.
>
> **How to use:**
> 1. Copy this file for each new project and rename it.
> 2. Fill in every `[bracket]`. Leave nothing vague.
> 3. Anything you can't answer becomes an **assumption with an owner** (Section 7).
> 4. Fill it out *with your PM* in a 30–45 min requirements session, then share for a 48-hour stakeholder review.
> 5. Don't start detailed design until the **Readiness check** (Section 8) passes.
>
> See **Team-Handbook.md** for the scripts, checklists, and examples referenced throughout.

**Project:** [Project Name]
**Designer:** [Your name]
**PM / Partner:** [PM name]
**Date started:** [date]
**Status:** ☐ Draft ☐ In review (until [date + 48h]) ☐ Confirmed

---

## Section 1 — Business context & success metrics

**What problem are we solving / opportunity we're pursuing?**
[Describe the business problem or opportunity]

**How does this support business goals?**
[Link to a specific business objective]

**What triggered this project?**
[Event, data, complaint, strategy shift, etc.]

**Success metrics** — how will we know it worked?

| Metric | Current | Target | Timeline | Who tracks post-launch |
|--------|---------|--------|----------|------------------------|
| [metric] | [current] | [target] | [by when] | [owner] |

> If no metric exists yet: "What metric would you expect to change if we're successful?" Define at least one.
> Ask to be included in reviewing results.

---

## Section 2 — Users & problems

**Who are the users?**
[Specific user type(s)/segment(s) — not just "users"]

**What do we know about them?**
[Behaviors, context, existing research]

**Problems (mark each validated vs. assumed):**

| Problem | Validated or Assumed? | Evidence (if validated) |
|---------|----------------------|-------------------------|
| [problem] | [Validated / Assumed] | [analytics / interviews / tickets / none] |

**What research exists?**
[Links / summary. If none: note that we're designing on assumptions — see Section 7.]

---

## Section 3 — Scope boundaries

> First run the readiness check: can you answer *"What part of the experience are we changing, and why?"*
> without guessing? If not, run the 7-Step Scope Funnel (see handbook) before completing this section.

**What's IN scope (this phase):**
- [flow / screen / step / task]
- [flow / screen / step / task]

**What's explicitly OUT of scope:**
- [excluded item]
- [excluded item]

**Why this scope? (prioritisation rationale):**
[Which driver of the problem is #1, and the evidence/method used to decide]

**Deliverables I'll produce:**
- [e.g., mid-fi flows, high-fi UI, prototype, handoff specs]

**Deliverables NOT included:**
- [e.g., detailed research, admin features]

**Flow entry/exit points:**
- Users start at: [where]
- Users end at: [where]

**Phases (if applicable):**
- **Phase 1 (now):** [objectives] — timeline [dates]
- **Future phases:** [parked items]

**Confidence level:** ☐ High ☐ Medium ☐ Low

---

## Section 4 — Constraints, dependencies & risks

**Technical constraints / what I can work with:**
[Current capabilities, available components/patterns, platform constraints]

**What would require additional development:**
[New requirements, integrations, custom components]

**Dependencies (systems, teams, tools, other flows):**
[List — verify with PM/engineering]

**Known risks:**
- [risk] → [mitigation or "monitor"]
- [risk] → [mitigation or "monitor"]

---

## Section 5 — Stakeholders & communication

**Tier 1 — Core team** (involved in all decisions): [names]
**Tier 2 — Key stakeholders** (involved at milestones): [names]
**Tier 3 — Informed** (email updates only): [names]

**How do they want updates?**
[Cadence / channel]

**Review protocol:**
Shared for review on [date]. Concerns flagged by [date + 48h]. After that, changes go through the change
protocol (assess impact on scope & timeline).

---

## Section 6 — Design brief

> Pick ONE format that fits this project. Delete the others. Guidance for each is in the handbook.
> Rule of thumb: **Problem statement** or **User need** for most projects; **Hypothesis** when testing a
> direction; **Opportunity** for enhancements; **Principles-led** for broad projects; **User story** for
> well-defined features; **Usability improvement** for fixing existing UX.

<details open>
<summary><strong>Option A — Problem statement</strong></summary>

- **Who** is affected? [user type/group]
- **What** is the problem? [what users can't do / struggle with]
- **Where** does it occur? [location in product/journey]
- **When** does it occur? [context/trigger]
- **Why** does it occur? [root cause]
- **Why** is this important? [impact on users & business]
</details>

<details>
<summary><strong>Option B — User need statement</strong></summary>

**[User type]** needs **[specific need]** in order to accomplish **[goal]**.
- **Context:** [when/where the need arises]
- **Current pain points:** [what makes it hard now]
- **Success looks like:** [what "met" looks like]
</details>

<details>
<summary><strong>Option C — Opportunity statement</strong></summary>

- **The opportunity:** [what could be improved]
- **Current state:** [working, but could be better]
- **Desired state:** [enhanced experience]
- **Why this matters:** [user/business value]
</details>

<details>
<summary><strong>Option D — User story</strong></summary>

**As a** [user type], **I want to** [action/feature], **So that** [benefit].
- **Acceptance criteria:** [1] · [2] · [3] · [4]
- **Constraints:** [technical/timeline/scope]
</details>

<details>
<summary><strong>Option E — Principles-led brief</strong></summary>

**Project/Feature:** [what you're designing]
**Core principles (4–7):**
1. **[Principle]** — [what it means in practice]
2. **[Principle]** — [what it means in practice]
3. **[Principle]** — [what it means in practice]
4. **[Principle]** — [what it means in practice]
</details>

<details>
<summary><strong>Option F — Usability improvement</strong></summary>

- **Current state:** [what exists and why it's problematic]
- **Usability issues:** Violates [heuristic]: [how] · Violates [heuristic]: [how]
- **Improved state:** [what better looks like]
- **Expected impact:** [what improves / benefits]
- **Constraints (optional):** [technical/timeline/scope]
</details>

<details>
<summary><strong>Option G — Hypothesis statement</strong></summary>

**We believe that** [specific change] **for** [user group] **will result in** [measurable outcome]
**because** [assumptions about why this will work].
- **Biggest risks (optional):** [what we might be wrong about]
- **Mitigation (optional):** [how we'll reduce the risk]
</details>

---

## Section 7 — Assumptions & open questions

> Every unknown gets an owner and a validation method — otherwise nobody follows up. Handed a solution?
> Log it here as a hypothesis marked "needs validation" (see Problem Extraction in the handbook).

| # | Assumption / open question | Owner | How we'll validate | Due |
|---|----------------------------|-------|--------------------|-----|
| 1 | [assumption] | [name] | [interviews / analytics / competitive / concept test] | [date] |
| 2 | [assumption] | [name] | [method] | [date] |

**Validation options (scrappy):** 5 user interviews (~1 wk) · competitive analysis (~2 days) · data analysis
of existing behavior (~3 days) · concept testing with a prototype (~1 wk).

---

## Section 8 — Readiness check (gate before designing)

**"Am I really ready?" diagnostic:**
- [ ] I can explain this project to a stranger in 2 minutes
- [ ] I can answer "why are we doing this?" with a specific business metric
- [ ] I know what "done" looks like (scope + success metrics)

**Scope readiness:**
- [ ] I know exactly which flows/steps/screens/tasks are in focus
- [ ] I know what's explicitly out of scope
- [ ] I can explain the prioritisation rationale to someone else
- [ ] I know the dependencies and what might block the design
- [ ] The team agrees on where the problem lives (same part of the experience)
- [ ] I could draw a box around what I'm responsible for — and what I'm not
- [ ] Scope feels manageable, not vague or giant

**Alignment:**
- [ ] I've done a PM 1-on-1 on the design brief
- [ ] The brief has been shared for stakeholder review (deadline: [date])

> ⭐ **Simple rule:** If you can answer *"What part of the experience are we changing, and why?"* without
> hesitating → you're ready. If your answer starts with "I think maybe…" → go back to Section 3 and run the
> 7-Step Scope Funnel.

**Ready to design?** ☐ Yes — kickoff on [date] ☐ Not yet — blockers: [list]
