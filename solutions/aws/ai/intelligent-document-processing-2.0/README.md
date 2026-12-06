# Intelligent Document Processing

**Provider:** AWS | **Category:** AI | **Version:** 2.0 | **Status:** Draft

## Overview

Automates extraction, classification, and routing of business documents — invoices, contracts, forms, and reports — using AWS AI services, with human review for low-confidence results.

This is the EO Framework 2.0 build of the Intelligent Document Processing solution, authored directly against the [2.0 specification](https://github.com/eoframework/eof-specifications). It is a fresh, greenfield build rather than a migration of the [1.0 solution](../intelligent-document-processing/) in the sibling folder, which remains available for reference during the transition.

## Package Contents

| EO Artifact | File | Status |
|-------------|------|--------|
| Discovery Questionnaire | `presales/raw/discovery-questionnaire.csv` | Complete (18 Essential, 22 Detailed) |
| Level of Effort | `presales/raw/level-of-effort.csv` | Complete (price matches SOW §8) |
| Infrastructure Costs | `presales/raw/infrastructure-costs.csv` | Complete (3-year total USD 60,841; AWS list prices dated 2026-12-05) |
| Solution Briefing | `presales/raw/solution-briefing.md` | Complete (8 slides; optional DevOps & Operations and Relevant Experience slides omitted) |
| Commercial Summary | `presales/raw/commercial-summary.md` | Complete (3 slides; generated from SOW §8 and Infrastructure Costs) |
| Statement of Work | `presales/raw/statement-of-work.md` | Complete (draft for review) |
| Project Plan | `delivery/raw/project-plan.csv` | Complete (baseline: 5 phases, 3 releases, 6 milestones, gates G2 to G5) |
| Detailed Design | `delivery/raw/detailed-design.md` | Planned |
| Configuration | `delivery/raw/configuration.csv` | Planned |
| Implementation Guide | `delivery/raw/implementation-guide.md` | Planned |
| Test Plan | `delivery/raw/test-plan.csv` | Planned |
| Closeout Presentation | `delivery/raw/closeout-presentation.md` | Planned |
| Architecture Diagrams | `assets/diagrams/` | Complete (application + technology views) |
| Automation (Terraform) | `delivery/automation/terraform/` | Planned |

Effort Actuals (DL-07) is not present — per [solution-package.md](https://github.com/eoframework/eof-specifications/blob/main/eo-operating-model/structure/solution-package.md), reference solutions carry no Effort Actuals; it is created per engagement from G2.

## Getting Started

This package is under active construction. Artifacts are being authored directly against their [EO Artifact specifications](https://github.com/eoframework/eof-specifications/tree/main/eo-artifacts), in dependency order, following the EO Lifecycle: Level of Effort and Discovery Questionnaire first; then Infrastructure Costs, whose sizing, 3-year total, and licenses the Statement of Work uses; then the Statement of Work, which issues the scope and deliverable IDs that delivery artifacts trace to.

Each artifact is checked against its own specification's Quality Checklist before being marked complete above. Rendered outputs (`.xlsx`/`.docx`/`.pptx`) are not yet generated — `eof-tools`'s converters are still built against the 1.0 structure and have not been updated for 2.0 yet.

## Prerequisites

- AWS account with appropriate IAM permissions
- AWS CLI v2 configured with credentials
- Terraform 1.10+ (for infrastructure deployment)
