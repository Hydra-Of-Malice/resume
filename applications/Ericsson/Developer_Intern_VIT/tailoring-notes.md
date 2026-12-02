# Ericsson Intern_VIT (794818) tailoring notes

## Factual basis

Master resume, the Maxim AI variant (RelayProof, hackathon wins), `swaplearn-projects.json` and the user's Unstop profile data. No new employment, dates, metrics or skills were added.

## Reading the JD

CEE10 (Cloud Execution Environment), SDI3 (Software Defined Infrastructure) and GDCE are Ericsson-internal platforms. The candidate has no experience with them, so the resume does not name them. It targets the parts of the JD the candidate can prove: requirement analysis, system and architecture design, integration, upgrades of live systems, documentation, knowledge sharing, collaboration and AWS public cloud.

## Decisions

- Headline: `AI Engineer | Software Design, Integration and Cloud`.
- Summary and a "Design and integration" skills line mirror the JD's development lifecycle wording.
- Cloud line leads with Azure and AWS. **Google GCP is omitted** because no source verifies it.
- RelayProof added as the lead project: integration into an existing Go codebase, canary rollback (upgrade safety) and developer documentation (knowledge sharing).
- New "Collaboration and Community" section covers the knowledge-sharing and innovation asks. No mentoring claim is made because nothing verifies one.
- Dropped for one page: Defect Forge, AI Teacher, ORQUIS, Who Said What Brain, AI-framework skills line, school marks.

## Cover letter

`Aditya_Arnav_Ericsson_Cover_Letter.tex/.pdf`. Says openly that the candidate has not used CEE10, SDI3, GDCE or GCP, and frames them as the first things to learn.

## Verification

Both compiled with XeLaTeX via `build_resume.py`, twice, no overflow warnings. Resume: one A4 page. Cover letter: one A4 page.
