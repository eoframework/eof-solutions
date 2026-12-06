---
artifact_id: PS-04
artifact: solution-briefing
eof_spec_version: "2.0"
solution: intelligent-document-processing-2.0
client_name: "[Client Name]"
provider: aws
audience: CT
version: "1.0"
status: draft
owner_role: PSA
last_updated: 2026-12-05
presenter_name: "[Presenter Name]"
presentation_date: "[Presentation Date]"
---

# Solution Briefing

## Title

### Intelligent Document Processing on AWS

- [Client Name]
- [Presentation Date]
- [Presenter Name]

## Business Priorities & Value

### The solution serves three business priorities, each with a proposed target

| Priority | Value the solution adds | Proposed target |
|----------|-------------------------|-----------------|
| Staff capacity | Fields extracted automatically; staff review only exceptions | At least 80% of documents need no manual data entry |
| Processing speed | Documents processed on arrival, around the clock | Results available within 15 minutes for straight-through documents |
| Data protection | Personal data detected and flagged before results are released | Personal data flagged before results reach the ERP system |

Table: Business Priorities, Value, and Proposed Targets

**Notes:** These priorities are proposed from the discovery conversation and are confirmed with the Client's answer to BUS-001. Each target is a target, not a commitment: it depends on document quality and on review rules that the Client sets. The 80% target follows from sizing human review for up to 15% of documents.

## Scope Understanding

### Twenty-one units of work across eleven types, delivered in 16 weeks

| Work Item Type | Quantity | Complexity |
|----------------|------:|------------|
| Workflows (orchestration, human review) | 2 | 1 Complex, 1 Medium |
| AWS AI services (Textract, Comprehend) | 2 | 2 Medium |
| Inbound channels (email, SFTP) | 2 | 1 Simple, 1 Medium |
| Outbound integration (ERP/Accounts Payable) | 1 | 1 Medium |
| Data stores (documents, results) | 2 | 2 Simple |
| Reviewer task template | 1 | 1 Medium |
| Infrastructure as code modules | 5 | 5 Medium |
| Environments (production, test, disaster recovery) | 3 | 3 Simple |
| CI/CD pipeline | 1 | 1 Simple |
| Security and compliance controls | 1 | 1 Medium |
| Disaster recovery failover automation | 1 | 1 Medium |

Table: Work Items by Type and Complexity

Not in scope:

- Custom machine learning models or custom classifiers
- Changes to the ERP/Accounts Payable or other Client systems
- Processing of historical document backlogs

**Notes:** Counts come from the estimate. Scale assumes 5,000 documents per month, three document types, two intake channels besides the API, and one receiving system. The full scope and out-of-scope list are in the Statement of Work, Section 3.

## Application Architecture

### Documents flow from intake through extraction and review to the ERP system

![Application view](../../assets/diagrams/architecture-application.png)

Figure: Application View

- Three intake paths: upload API, shared email inbox, ERP SFTP feed
- Extraction and personal data detection run automatically per document
- Low-confidence results go to human reviewers before export

**Notes:** Each document is tracked from receipt to export in a status table, so its processing stage is visible at any time. Reviewers see extracted fields beside the source document.

## Technology Architecture

### A serverless AWS platform with a warm standby in a second Region

![Technology view](../../assets/diagrams/architecture-technology.png)

Figure: Technology View

- Serverless services: no servers to patch; capacity follows document volume
- Warm standby in us-west-2 meets RTO 4 hours, RPO 1 hour
- All three environments built from Terraform code through a pipeline

**Notes:** Three entry points face the internet: the API behind a web application firewall, email receiving, and the SFTP endpoint. Their controls are set in the Detailed Design and agreed at the design sign-off (G3). Data is encrypted with Client-controlled keys in both Regions.

## Approach & Release Plan

### Five phases over 16 weeks, with releases every two weeks and go-live in week 13

| Phase | Weeks | Outcome |
|-------|-------|---------|
| Mobilize | 1 to 2 | Plan approved; detailed questions answered |
| Design | 3 to 4 | Detailed Design approved (G3) |
| Build | 5 to 10 | Releases R-01, R-02, R-03 system tested |
| Validate | 11 to 12 | UAT, rollback and failover tests, training; go/no-go (G4) |
| Transition | 13 to 16 | Go-live in week 13; four weeks of hypercare; operations handover |

Table: Phases and Release Plan

- R-01, weeks 5 to 6: platform, storage, security controls
- R-02, weeks 7 to 8: processing, extraction, human review
- R-03, weeks 9 to 10: intake channels, ERP export, pipeline, failover

**Notes:** Each release ends with a review of its system test results with the Client Technical Owner. Training precedes go-live so reviewers and the operations team are ready at G4.

## Dependencies & Success Factors

### Four Client dependencies drive the schedule; three factors drive success

| Dependency | Needed By | Schedule Impact | Cost Impact |
|------------|-----------|:---------------:|:-----------:|
| DEP-01 AWS accounts with access for Provider engineers | Week 2 | 3 | 2 |
| DEP-03 Representative sample documents for each document type | Week 3 | 3 | 2 |
| DEP-04 ERP/Accounts Payable interface documentation and test location | Week 3 | 3 | 2 |
| DEP-10 Business SMEs available for UAT | Week 11 | 3 | 2 |

Table: Top Client Dependencies (impact on the 1-to-3 scale)

Success factors:

- Sample documents include the poorest-quality scans received today
- Business owners agree human review rules during Design
- Operations team joins from Validate, before takeover

**Notes:** Impact ratings use the 1-to-3 scale: 3 means a delay could move go-live. The full list of eleven dependencies and the assumptions behind the plan are in the Statement of Work, Section 7.

## Next Steps

### Five actions lead to a signed Statement of Work

| Action | Owner | Date |
|--------|-------|------|
| Answer the Essential discovery questions still open | Client Project Lead | [Date] |
| Review this briefing and the draft Statement of Work | Client Technical Owner | [Date] |
| Confirm AWS accounts and approved Regions | Client Technical Owner | [Date] |
| Provide sample documents for each document type | Business SME | [Date] |
| Agree final Statement of Work for signature | Executive Sponsor, Provider Account Executive | [Date] |

Table: Next Steps

**Notes:** Answers that differ from the assumptions in the Statement of Work are reflected in the final version before signature.
