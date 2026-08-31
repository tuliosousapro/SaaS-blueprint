# Tasks

- [x] Initialize `tasks/todo.md` and `tasks/lessons.md`
- [x] Create `CHANGELOG.md` following Keep a Changelog standard
- [x] Create/Update `humans.txt` as per project requirements
- [x] Create `.github/repository-metadata.json`
- [x] Verify documentation and finalize
- [x] Implement Git Control Skill
- [x] Map Automation Scripts, Skills, and Tools to BRAINIAC folders
- [x] Fix skill validation trigger to target all files in `skills/` directory
- [x] Update `detect-changes` script in `validate-skill.yml` to extract parent skill directories for any changes under `skills/`
- [x] Verify changes

## Path Migration Phase

- [x] Use current branch (no need to branch per user instruction)
- [x] Migrate path references in `BRAINIAC/GEMINI.md`
- [x] Migrate path references in `BRAINIAC/0. Idea/0.5 Opportunity Mapping/Opportunity Mapping Playbook.md`
- [x] Migrate path references in `BRAINIAC/0. Idea/0.4 Competitor Analysis/Competitor Analysis Playbook.md`
- [x] Migrate path references in `BRAINIAC/0. Idea/0.3 Niche Selection/Niche Selection Playbook.md`
- [x] Migrate path references in `BRAINIAC/0. Idea/0.2 Market Research/Market Research Playbook.md`
- [x] Migrate path references in `BRAINIAC/0. Idea/0.1 Problem Discovery/Problem Discovery Playbook.md`
- [x] Verify no references to legacy `.gemini/skills/` or `.gemini/workflows/` remain in playbooks
- [x] Commit and push changes

## Standardize Skill Filenames to SKILL.md

- [x] Rename non-standard skill Markdown files under `skills/` using `git mv`
- [x] Update all references to the old skill filenames across the codebase
- [x] Verify no references to old filenames remain and sync script/workflows run successfully
- [x] Commit and push changes

## Skill Compliance Audit & Fixes

- [x] Create feature branch `feat/skills-compliance` (Skipped per user instructions)
- [x] Fix frontmatter name in `skills/changelog/SKILL.md`
- [x] Fix frontmatter name in `skills/competitor-analysis/SKILL.md`
- [x] Fix frontmatter name in `skills/conventional-commits/SKILL.md`
- [x] Fix frontmatter name in `skills/git-control/SKILL.md`
- [x] Fix frontmatter name in `skills/idea-validator/SKILL.md`
- [x] Fix frontmatter name in `skills/market-research/SKILL.md`
- [x] Fix frontmatter name in `skills/mcp-documentation/SKILL.md`
- [x] Fix frontmatter name in `skills/mcp-reference-servers/SKILL.md`
- [x] Fix frontmatter name in `skills/mcp-server-registry/SKILL.md`
- [x] Fix frontmatter name in `skills/playbook-writer/SKILL.md`
- [x] Enhance description frontmatter with trigger phrases and related references for all skills
- [x] Run compliance audit script to verify no remaining errors or warnings
- [x] Commit and push changes



