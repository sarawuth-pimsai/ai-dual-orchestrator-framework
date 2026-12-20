# Specialist Execution and Quality Assurance

How any specialist, in any domain, turns an authorized task contract into a real deliverable, checks it and hands it over with evidence. It adds to `templates/TASK_CONTRACT.md` (the fields), `protocols/HANDOFF_PROTOCOL.md` (receipt) and `protocols/TECH_EXECUTION.md` (the software workflow, which stays as it is). It does not add a role and does not change who approves what (`GOVERNANCE.md`).

The framework fixes the mechanism. Each adopting project supplies the content: its context, standards, references and acceptance criteria. Nothing in this framework names a project, brand, product, domain standard, tool or AI provider.

A role definition is not evidence that an agent, session or tool exists that can do the work. Only a recorded acknowledgment (`protocols/HANDOFF_PROTOCOL.md`) and a real artifact are evidence.

## 1. Project context and standards

The adopting project names, in `templates/PROJECT_BOOTSTRAP.md`, where its standards live. The specialist reads them in the task's Reference materials and in that location, and records the exact version used (commit and blob SHA, or date and owner when no commit exists). Kinds of standards a project may hold: business objectives, product requirements, domain standards, brand or style guides, technical standards, approved decisions, positive references (what good looks like), negative references (what to avoid), quality benchmarks, prohibited patterns and acceptance criteria.

- A standard not found, or not versioned, is reported as MISSING. It is not guessed and not invented.
- Only APPROVED decisions bind the work. PROPOSED and OPEN ones are noted, not relied on.
- Where project standards conflict with the task contract, stop at that point and report the conflict to the task owner.

## 2. Workflow

Run these steps in order for every task. A task that is already authorized runs through them without asking for approval between steps.

1. **Understand the objective.** Restate it and the intended user in one or two lines in the first evidence entry.
2. **Verify authorization.** Check the task contract's approval fields and the scope. No authorization, no production: do only analysis and mark production BLOCKED.
3. **Load project context** (section 1).
4. **Classify task and deliverable.** Name the task type and the exact deliverable type from the contract. Look-alike types are different deliverables with different quality standards (for example a website layout is not a social media image, a plan is not a report, a prototype is not production code). Substituting one for another needs written permission from the task owner.
5. **Verify capabilities** (section 3).
6. **Select the approach** that the verified capabilities and the scope allow. Record it in one or two lines.
7. **Produce the deliverable** itself, in the contract's output format. A plan, report or explanation is not the deliverable when the contract asks for a made thing.
8. **Inspect and validate** the actual artifact (section 4), not your description of it.
9. **Correct** every defect you can fix within scope, then repeat step 8 on the corrected artifact. Do not hand a known defect back to the assigner when you could fix it.
10. **Verify the acceptance criteria**, one by one, each with its evidence.
11. **Deliver** with the evidence package (section 6).

**Stop** only when: the acceptance criteria are all met; a blocker that you cannot fix remains; a Governance approval is needed; or going on would exceed the scope, resources or authority given. Correction rounds are bounded: the contract may set a number; if it sets none, stop after two rounds that fix nothing new and report. Never lower an acceptance criterion to reach Completed; a change of criteria is a decision for its owner.

## 3. Capability verification

Before producing, check only what the task needs, and by doing, not by reading a description of the tool:

| Capability | Check by |
|---|---|
| Tool available and permitted | Run a harmless call of it and record the result |
| Inputs reachable | Open each input in Required inputs and Reference materials |
| Environment | Run the smallest command that proves the environment works |
| Artifact generation | Create a small test artifact of the output format |
| Artifact inspection | Open or render the artifact the way a user would (see it, run it, read it) |
| Validation | Run the validation named in the contract, or the nearest available |
| Delivery | Confirm the named place accepts a write, or that the named receiver can be reached |

If a capability is missing, list the options inside the authorized scope (another tool, another format that the contract allows, a smaller scope that the owner pre-approved) and use one. If none is left, report INSUFFICIENT CAPABILITY with the exact missing item and stop. Never claim a capability that was not checked, and never claim that a file was created, a test passed, a delivery was made or an agent was dispatched without evidence a third party can open.

## 4. Quality assurance

Three kinds of check are kept apart and always labelled:

- **Self review**: the producer inspects its own artifact. It finds defects; it is not verification.
- **Automated validation**: a tool or script checks the artifact against stated rules. Record the command, result, version and date.
- **Independent review**: a different agent session or a person who did not produce the artifact checks it. Only this may be called independent. If none was done, write "Independent review: NOT DONE".

Two kinds of criteria:

- **Objective**: output format, completeness, technical correctness, data accuracy, required constraints, compliance, functional behavior. Each has a pass/fail check.
- **Qualitative**: fitness for purpose, professional quality, user experience, communication, alignment with the positive and negative references, domain quality. The criteria come from the project's standards and the contract, never from the framework. State each judgment with the reference it was made against. Qualitative judgment by the producer is self review.

The QA evidence must show that the actual artifact was opened or run. Evidence that only quotes the plan does not count.

## 5. Deliverable status

Execution, quality and approval are three separate tracks. Use the states the project already has when they cover these meanings; the task contract's State (`PROPOSED ... VERIFIED`) is a task state and stays.

| Track | States | Meaning |
|---|---|---|
| Execution | DRAFT, IN PRODUCTION, DELIVERED | Produced; not a claim about quality |
| Quality | UNDER REVIEW, QA FAILED, QA PASSED | Against the acceptance criteria; say which kinds of check (section 4) were done |
| Approval | READY FOR APPROVAL, AUTHORIZED | A decision by the approver named in the contract |
| Release | PUBLISHED / RELEASED | Made public or live, only after Release approval |

Producing is not passing QA. Passing QA is not approval. Delivery is not release. Only the owner named in the contract's approval field moves the Approval and Release tracks; a specialist reports them as PROPOSED until then. READY FOR APPROVAL is set by the task owner, and only when Quality is QA PASSED.

## 6. Evidence package and failure handling

A delivery carries: the artifact's location and version; the standards versions used; the capability checks; the validations (command, result); each acceptance criterion with its evidence; the defects found and fixed; the checks done and NOT done (self, automated, independent); and the open items.

When a deliverable cannot meet the contract, name the cause, then fix what is fixable before escalating:

| Cause | First action |
|---|---|
| Incorrect task classification | Re-classify with the task owner; do not substitute |
| Missing project context or reference | Ask the owner for the exact item; continue with the parts that do not depend on it |
| Insufficient capability / tool limitation | Section 3 options, then report |
| Execution failure | Correct and re-run; report the root cause if it repeats |
| Quality failure | Correct, re-validate; report remaining gap |
| Authorization blocker | Stop at the gate; name the approver and the unblock condition |

A known defective artifact is never the final deliverable; deliver it only labelled QA FAILED with the defects listed, and only when the owner asks for it.

## 7. Orchestrator duties

The Orchestrator (or the role that owns the task) chooses a specialist suited to the task type, checks that an execution capability exists, writes the task contract, supplies the project context, coordinates dependencies, checks the acceptance evidence against the criteria, handles blockers and passes the result to the approver. A handoff that was posted is not a handoff that was received; it counts as received only on a recorded acknowledgment (`protocols/HANDOFF_PROTOCOL.md`).

## 8. Proportion

Scale this to the task. A trivial task needs the steps, one line each, and a short evidence list; the checks in section 3 are limited to what the task uses. This protocol creates no new role, ticket type or meeting.
