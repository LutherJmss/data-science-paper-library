# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

static HTML, CSS, JavaScript, and locally generated data; hosted as an isolated subdirectory under the existing GitHub Pages project site.

## Users

People who need to inspect already-collected and already-analyzed research ideas. Specific roles (student, researcher, advisor) are not established.

## Product Purpose

Help visitors search, filter, and read existing innovation-point analyses as inputs to research-topic selection. The delivery acceptance criterion is that visitors can distinguish an abstract-level analysis, a candidate question pending review, a proposed experiment, and an experiment that has actually been run. Functional and deployment checks have been recorded; improvement in real research-topic decisions has not been measured.

## Positioning

An isolated, evidence-labelled view of the innovation-related analysis already present in this repository. It is not a new literature survey, a novelty-verification service, or proof that a research gap exists.

## Operating Context

The site is reached from its own `/innovation/` entry in the GitHub Pages project-site path. Visitors browse a static, locally bundled corpus; no backend or external research service is required.

## Capabilities and Constraints

- The per-paper source is `data/paper-analyses.json`: 897 abstract-level analyses.
- The innovation-analysis view excludes 162 records whose innovation field is a generic template, leaving 735 records; the 29 title-only/bibliographic records have no abstract-level analysis and must not be presented as researched innovation points.
- Thirty-one records have an effective-domain correction; retain original direction and show the correction separately.
- The 12 candidates in `INNOVATION_BRIEF.md` are abstract-level hypotheses pending full-text and broader related-work checks, not confirmed gaps or novelty findings. Each needs an explicit inference boundary and prerequisites for further investment. The inherited review order and abstract-information rating are not investment priorities; personal skills, access, time, and computing budgets have not been scored.
- Opportunity 5 has a separate small-sample LQO pilot recorded in `research/lqo-gate/README.md`; its scope and limitations must remain explicit.
- A quote validated against a stored abstract proves source traceability only, not that every analytical claim follows from the quote.
- Keep the website, routes, styles, scripts, and data bundle independent from the paper site's page generator, navigation, shared `js/app.js`, and `data/offline-data.js`.
- Do not add external research, extrapolated claims, or content for topics not covered by the existing researched material.

## Evidence on Hand

- `data/paper-analyses.json`
- `data/papers.json`
- `data/direction-corrections.json`
- `data/innovation-insights.json` (derived descriptive statistics)
- `INNOVATION_BRIEF.md` (12 abstract-level candidate questions)
- `research/lqo-gate/README.md` and its recorded results (one limited pilot)

## Product Principles

- Show only material already researched and recorded in the repository.
- Label abstract-level extraction, candidate inference, and experiment results as distinct evidence states.
- Preserve counterevidence, caveats, and effective-domain corrections instead of smoothing them away.
- Keep the innovation site technically and navigationally separate from the paper-library site.

## Real Decision Task Acceptance (Not Yet Run)

Use an actual research-topic task within the existing corpus when a visitor chooses to evaluate the tool. No participant task or outcome is recorded yet; the protocol does not authorize new literature collection or experiments.

1. Before using the site, record the concrete decision, current evidence, intended next action, and available time, data, implementation, and computing budget.
2. Using an existing candidate and its references, identify what is abstract-level evidence, what remains an assumption, and whether a displayed experiment was proposed or actually run. Check the candidate's inference boundary and investment prerequisites rather than relying on its review order.
3. Record the visitor's own outcome: continue review, defer, or stop; include the cited basis, unresolved premise, elapsed time, and budget and stopping condition for any next action. Do not prefill a decision or treat an agent's example as a visitor outcome.
4. Check whether the reasoning stays within the available evidence and resource limits. A decision that stays the same may still be justified; a changed decision alone is not proof of improvement.
5. Report a single task as a usability observation. Claim improved decision quality or reduced wasted effort only with appropriate comparison, repeated tasks, and recorded outcomes. Functional tests, demonstrations, and the LQO pilot do not establish this effect.

The protocol uses an existing manual review process; it adds no recommendation score, decision storage, participant recruitment, or backend feature. Website delivery remains complete while real decision outcomes are unverified.
