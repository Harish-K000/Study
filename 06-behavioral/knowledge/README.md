# Behavioral knowledge graph — active preparation V2
Updated 2026-12-29. Scope: behavioral stories only. No standalone technical curriculum.

## Read order
1. This page and graph.json (current routing and gap ledger).
2. ../INTERVIEW_ANSWER_STANDARD.md (evidence and STAR-L rules).
3. ../AMAZON_SDE2_CHAT_HANDOFF.md and ../Final_Story_Amazon_Leadership.md (canonical incident evidence; older checkpoints are history).
4. The relevant ../modules/ or ../stories/ source.
5. reviews/S06.md (first active post-interview repair).

## Knowledge tree and feedback
```mermaid
flowchart TD
 A[Actual interview question] --> B[Required competency]
 B --> C[Distinct story ID]
 C --> D[Historical evidence]
 C --> E[Engineering decision and lifecycle]
 C --> F[Observed follow-up gap]
 D --> G[STAR-L draft]
 E --> G
 F --> H[Targeted reconstruction]
 H --> I{Evidence verified?}
 I -->|Yes| D
 I -->|No| J[Label as hypothesis or learning example]
 G --> K[Independent mock and readiness gate]
 K -->|Weak| F
 K -->|80 plus and all gates| L[Ready for interview]
```

Graph JSON is the authoritative V2 routing/gap ledger, not proof of facts. Each node connects to its source, reported outcome, usage and missing evidence. Question records connect interview prompts to requirements. This is a deterministic evidence/feedback workflow, not trained ML, autonomous background work or automatic RAG.

## Evaluation
Use 100-point rubric in graph.json. Each criterion is scored only after reviewing its evidence; unknowns remain unknown, never silently receive full credit. An 80/100 score is necessary but insufficient: all hard gates must pass. Never mark a story ready from a script alone. Update the graph with actual new evidence and a review date; do not fill historical blanks by generating plausible code. Technical examples use conditional phrasing and remain separate. Actual use in prior SDE II loop is tracked, not a permanent exclusion for a different hiring loop.

## Repository consolidation
- Keep original incident numbering from 16_STORY_MASTER_BANK.md; S13 is second Dive Deep, S14 second Highest Standards, S15 second Ownership, S16 disagreement. Failure and employer are separate gap IDs until a distinct incident is established.
- README and handoff's October Q3 checkpoint is historical (standard notes CO Q1 under revision). V2 active checkpoint is S06, CRM performance.
- Final_Story_Amazon_Leadership.md and Amazon_SDEII_Action_Focused_STAR_Guide.md retain useful practice questions and provenance; treat as legacy reference, not a ready-story list. Fictional details excluded.
- 16_STORY_MASTER_BANK.md and AMAZON_LP_STORY_PROGRESS.md retain historical map/status. Their counts and 'approved for rehearsal' labels are not post-interview readiness certifications. Avoid duplicating the active ledger.
- Existing story files and Customer Obsession module remain evidence/reference. No file deleted. No coding/HLD/LLD sections outside behavioral are changed.
- Story 1 and legacy Story 17 share one initiative. Do not count twice. QA feedback is not customer complaint. No isolated 42% attribution for S2. Preserve specification-first motive for S3.
- Unknown failure story supplied to Akash: do not guess identity. No fictional CRM duplicate rule or Kafka zero-stock incident as history.

## Run checks
From repository root: `python3 06-behavioral/knowledge/check_graph.py`.
The checker validates structure, source paths, unique IDs, references and reports unresolved gaps; it does not assess historical truth or train a model.
