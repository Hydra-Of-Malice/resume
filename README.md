# Aditya Arnav — Resume

One repository for the master resume and all company-specific, job-tailored versions.

## Companies — latest user update first

Times use Asia/Kolkata (UTC+05:30). Timestamps are recorded processing times when exact message receipt times are unavailable. File edits and commits do not change this order.

| Company | Latest user update recorded | Role / resume | Job description |
| --- | --- | --- | --- |
| [Ericsson](applications/Ericsson/README.md) | 2026-12-02 (processing time) | [Developer, Intern_VIT 794818](applications/Ericsson/Developer_Intern_VIT/) | Supplied JD screenshot preserved verbatim; resume and cover letter |
| [Western Digital](applications/Western_Digital/README.md) | 2026-11-28 02:26:25 +05:30 | [PMO Intern](applications/Western_Digital/PMO_Intern/) | Researched IT PMO Project Analyst Intern role; third-party listing expired, official route preserved |
| [Rox](applications/Rox/README.md) | 2026-11-22 20:40:24 +05:30 | [Backend Platform Engineer BLR](applications/Rox/Backend_Platform_Engineer_BLR/) | Broad hiring screenshot; researched Bengaluru role, application plan and outreach drafts |
| [Swish](applications/Swish/README.md) | 2026-11-22 20:16:36 +05:30 | [Frontend and application workflow internship](applications/Swish/Frontend_Engineering_Intern/) | Supplied internship post; formatting revised with section dividers and aligned dates |
| [Rezerv](applications/Rezerv/README.md) | 2026-11-22 19:09:31 +05:30 | [AI Engineer](applications/Rezerv/AI_Engineer/) | Supplied recruiter screenshot and researched agentic AI role; Myanmar eligibility unconfirmed |
| [Cisco](applications/Cisco/README.md) | 2026-11-22 15:19:39 +05:30 | [Software Engineer 2025113](applications/Cisco/Software_Engineer_2025113/) | Official frontend / UX role; supplied application link preserved |
| [Commonwealth Bank of Australia (CBA)](applications/CBA/README.md) | 2026-11-20 03:17:26 +05:30 | [Campus graduate technology](applications/CBA/Campus_Graduate_Technology/) | Campus notice supplied; no specific JD |
| [Capgemini](applications/Capgemini/README.md) | 2026-11-20 02:51:45 +05:30 | [GenAI](applications/Capgemini/GenAI/) | Awaiting user |

Each company folder contains links, notes, and an update history. Each role folder contains resume sources and exports, tailoring notes, and the job descriptions supplied for that role. Future descriptions are preserved verbatim in timestamped files, with the latest linked from `job-description.md`.

## Naming convention

Use `Aditya_Arnav_<Company_Name>` for each tailored resume, with the appropriate extension:

- `Aditya_Arnav_Microsoft.pdf`
- `Aditya_Arnav_Microsoft.docx`
- `Aditya_Arnav_Microsoft.md`

Replace spaces with underscores in company names. Keep the same filename when revising a resume; Git records its history. For multiple roles at the same company, keep separate role folders so filenames remain consistent.

## Layout

```text
master/
  Aditya_Arnav_Master.<extension>
applications/
  <Company_Name>/
    <Job_Role>/
      job-description.md
      tailoring-notes.md
      Aditya_Arnav_<Company_Name>.<extension>
```

Keep the editable source and final export together in each role folder. The `master` folder holds the factual baseline; tailoring a company version does not replace it.

## Workflow

1. Add Aditya's current resume to `master/`.
2. Save the supplied job profile, company, role, and job link (if provided) in the relevant application folder.
3. Tailor the summary, skills, and experience emphasis using verified resume facts. Record material edits and any missing information in `tailoring-notes.md`.
4. Save the resume using the naming convention above and review the final export.
5. Commit each completed revision with a descriptive message, such as `resume(Microsoft): tailor for Software Engineer`.
6. Push the commits to the single GitHub repository named `resume` when authenticated access is available.

Use Git history for revisions rather than filenames such as `final_v2`. Keep the GitHub repository private by default because resumes may contain personal contact information.

## Current baseline

`master/Aditya_Arnav_Master.pdf` is an unchanged copy of the Capgemini PDF supplied by Aditya. It is the initial factual baseline, not a newly generalized resume. The Capgemini LaTeX version preserves its content without adding claims. The CBA variant adapts the summary, skills order and project order for a broad graduate technology application using the same factual baseline and documented official company research. A CBA campus notice has been supplied; no specific role JD or portfolio website has been provided.

The Cisco variant targets Software Engineer requisition 2025113 using the live official description, emphasizing React/JavaScript delivery, debugging, CI/CD and security/evaluation projects while retaining Zapper Edge AI and document-intelligence experience. It does not add unverified Figma skills or claim 2027 graduation eligibility.

The Rezerv AI Engineer variant emphasizes production LLM delivery, MCP tools, agent safeguards, evaluation and grounded analytics. It includes the verified portfolio, LinkedIn and GitHub links, plus an email draft and sourced application guide. Myanmar location eligibility, the two-year requirement and production Node.js depth remain explicit gaps. The master remains unchanged.

The Swish internship variant positions Aditya as an AI Engineer with React application and workflow delivery at Zapper Edge, supported by React/Go feature delivery at BlankSage. It targets the supplied frontend/app workflow internship without adding unverified React Native or native mobile experience. The user will upload it; files remain local.

The Rox variant targets the researched Bengaluru Backend Platform Engineer opening, emphasizing production LLM/inference services, data processing, agent controls and retrieval evaluation. It includes company research, official application links and unsent outreach drafts, while preserving 2027 graduation and unverified availability. The corrected LaTeX layout is compiled directly; files remain local.

The Western Digital variant targets the researched IT PMO Project Analyst Intern role in Bengaluru. It reframes the candidate's technical delivery around workflow coordination, documentation, issue triage, quality gates, reporting and operational handoff without inventing PMO tenure or unverified MS Project, Visio, Smartsheet or Jira experience. The indexed listing was expired when checked; the official application route and student eligibility guidance are preserved.
