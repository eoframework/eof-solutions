---
artifact_id: PS-05
artifact: statement-of-work
eof_spec_version: "2.0"
solution: intelligent-document-processing-2.0
client_name: "[Client Name]"
provider: aws
audience: CX
version: "1.0"
status: draft
owner_role: AE
last_updated: 2026-12-05
consulting_company: "[Provider Name]"
client_contact: "[Client Contact Name]"
provider_contact: "[Provider Contact Name]"
opportunity_no: "[Opportunity Reference]"
document_date: 2026-12-05
---

# Statement of Work

## 1. Summary

The Provider will deliver an Intelligent Document Processing solution on Amazon Web Services (AWS) that receives business documents, extracts their text, fields, and tables, detects entities and personal data, routes low-confidence results to human review, and delivers the extracted data to the Client's ERP/Accounts Payable system. The solution supports the Client's priority of reducing manual data entry, with a target of processing at least 80% of in-scope documents without manual data entry (a target under CL-07, not a commitment).

| Fact | Value |
|------|-------|
| Solution | Intelligent Document Processing on AWS |
| Engagement type | Implementation |
| Duration | 16 weeks, [Start Date] to [Go-Live Date] (go-live in week 13; hypercare to week 16) |
| Engagement value | USD 111,935 (fixed price) |
| Payment terms | Milestone-based (see §8) |
| Hypercare | 4 weeks after go-live |

Table: Key Facts

## 2. Solution Overview

Documents arrive through a secured upload API and through the Client's existing email and SFTP channels, and are stored in an input bucket. An orchestration workflow runs each document through text, form, and table extraction and entity detection, sends low-confidence results to human reviewers, and stores the results for export. Network, security, data, and operational design are set out in the Detailed Design and agreed at G3.

![Application view](../../assets/diagrams/architecture-application.png)

Figure: Application View

| Component | Purpose |
|-----------|---------|
| Amazon API Gateway and Amazon Cognito | Secured REST API for document upload and status; user sign-in for submitters and reviewers |
| Amazon S3 | Input bucket for received documents; output bucket for results |
| AWS Step Functions and AWS Lambda | Processing workflow that orchestrates each document from receipt to result |
| Amazon Textract | Text, form, and table extraction |
| Amazon Comprehend | Entity and personal data detection |
| Amazon Augmented AI | Human review of low-confidence results |
| Amazon DynamoDB | Processing status and extracted results |
| Amazon SES, AWS Transfer Family, and integration functions | Email and SFTP intake; export of results to the ERP/Accounts Payable system |

Table: Solution Components

## 3. Scope

This section states what the engagement delivers, the sizing values the price is based on, and what is excluded.

### 3.1 In Scope

Each scope item maps to work items in the Provider's estimate; testing, training, and hypercare for each item are included.

| ID | Scope Item | Work Items | Notes |
|----|-----------|------------|-------|
| SC-01 | Document intake API, user authentication, and processing orchestration | 1 × WFL (C) | |
| SC-02 | Text, form, and table extraction pipeline | 1 × AWS-AI (M) | Amazon Textract |
| SC-03 | Entity and personal data detection pipeline | 1 × AWS-AI (M) | Amazon Comprehend |
| SC-04 | Human review workflow for low-confidence results, including the reviewer task template | 1 × WFL (M), 1 × FRM (M) | Amazon Augmented AI |
| SC-05 | Inbound channels: shared email inbox and ERP SFTP batch feed | 2 × INB (1 S, 1 M) | |
| SC-06 | Export of extracted data to the Client's ERP/Accounts Payable system | 1 × OUT (M) | |
| SC-07 | Document and results storage | 2 × DBS (2 S) | |
| SC-08 | Infrastructure as code (Terraform) and environments: production, test, and disaster recovery | 5 × IAC (M), 3 × ENV (S) | |
| SC-09 | Security and compliance controls: threat detection, configuration compliance rules, web application firewall, and backup vault lock | 1 × POL (M) | |
| SC-10 | CI/CD pipeline for infrastructure code deployment | 1 × PIP (S) | |
| SC-11 | Disaster recovery: cross-Region replication and a tested failover runbook | 1 × SCR (M) | |

Table: In-Scope Items

### 3.2 Scope Parameters

The price is based on the following values. Exceeding them is a change under CL-03.

| Parameter | Value |
|-----------|-------|
| Business processes using extracted data | 1 (accounts payable invoice processing) |
| Document types | 3 |
| File formats | PDF, TIFF, JPEG, PNG |
| Document language | English |
| Documents per month | 5,000, average 3 pages per document, with no annual growth |
| Documents routed to human review | Up to 15% |
| Intake channels | 2, in addition to the upload API |
| Receiving systems | 1 |
| Application users (submitters and reviewers) | Up to 50 |
| Environments | 3 (production, test, disaster recovery) |
| AWS Regions | 2 (primary and disaster recovery) |
| Retention of documents and results | 3 years |
| Recovery objectives | RTO 4 hours; RPO 1 hour |

Table: Scope Parameters

### 3.3 Out of Scope

The following items are excluded, including items that might reasonably be assumed to be part of a document processing implementation.

- Custom machine learning models, custom classifiers, or Amazon Textract adapters
- Document types, formats, languages, or volumes beyond §3.2
- Changes to the Client's ERP/Accounts Payable system, email system, or other source and receiving systems
- Processing of historical document backlogs
- A user interface for document submission (submission is through the API and the intake channels in SC-05)
- AWS account creation, AWS Organization setup, or landing zone build
- Staffing of the human review workforce
- Reporting and analytics beyond operational monitoring
- Operation of the solution after hypercare

CL-06 Out of Scope. Any activity or deliverable not listed as in scope in Section 3 is out of scope and may be added only under CL-03.

## 4. Approach & Timeline

Delivery runs in five phases over 16 weeks, with Build delivered in three two-week releases.

### 4.1 Phases

Each phase ends when its exit criteria are met and the named role takes over.

| Phase | Weeks | Key Activities | Exit Criteria (handover → takeover) |
|-------|-------|----------------|-------------------------------------|
| Mobilize | 1 to 2 | Detailed tier discovery; project plan; AWS account access | Project plan approved; Detailed tier answered (Provider Delivery Lead → Client Project Lead) |
| Design | 3 to 4 | Detailed Design; Configuration; Test Plan | Detailed Design approved at G3 (Provider Technical Lead → Client Technical Owner) |
| Build | 5 to 10 | Releases R-01 to R-03; system test per release | All releases passed system test (Provider Technical Lead → Client Project Lead for UAT) |
| Validate | 11 to 12 | Integration test; UAT; rollback and failover tests; training | UAT sign-off; rollback tested; G4 Go (Provider Delivery Lead → Executive Sponsor) |
| Transition | 13 to 16 | Production deployment; hypercare; operations handover | Hypercare exit; operations takeover (Provider Delivery Lead → Operations Owner) |

Table: Delivery Phases

### 4.2 Release Schedule

Build is delivered in releases every two weeks.

| Release | Weeks | Scope Items |
|---------|-------|-------------|
| R-01 | 5 to 6 | SC-07, SC-08, SC-09 |
| R-02 | 7 to 8 | SC-01, SC-02, SC-03, SC-04 |
| R-03 | 9 to 10 | SC-05, SC-06, SC-10, SC-11 |

Table: Release Schedule

### 4.3 Milestones

Milestones marked as payment milestones are invoiced on acceptance under §8.

| ID | Milestone | Target Week | Payment Milestone |
|----|-----------|-------------|-------------------|
| M-1 | Project plan approved | 2 | No |
| M-2 | Detailed Design approved (G3) | 4 | Yes |
| M-3 | All releases passed system test | 10 | Yes |
| M-4 | UAT sign-off and G4 Go | 12 | Yes |
| M-5 | Production go-live | 13 | No |
| M-6 | Hypercare exit and operations takeover | 16 | Yes |

Table: Milestones

## 5. Deliverables & Acceptance

Each deliverable is accepted by the named Client role against the criteria below.

| ID | Deliverable | Phase | Format | Acceptance Criteria | Acceptor |
|----|-------------|-------|--------|---------------------|----------|
| DLV-01 | Project Plan | Mobilize | Workbook | AC-01.1 Phases, releases, and dependency dates consistent with this SOW | Client Project Lead |
| DLV-02 | Detailed Design and Configuration | Design | Document and workbook | AC-02.1 Every scope item in §3.1 is designed; AC-02.2 Approved at G3 | Client Technical Owner |
| DLV-03 | Test Plan | Design | Workbook | AC-03.1 Every test case traces to a scope item; AC-03.2 Includes rollback and failover tests | Client Technical Owner |
| DLV-04 | Built solution and infrastructure code, releases R-01 to R-03 | Build | Deployed solution; code in the Client repository | AC-04.1 System test cases for each release passed; AC-04.2 Test environment deployed from the infrastructure code through the CI/CD pipeline | Client Technical Owner |
| DLV-05 | Validated solution | Validate | Test results | AC-05.1 UAT cases executed with open defects within the Test Plan thresholds; AC-05.2 Failover to the disaster recovery Region completed within the §3.2 recovery objectives in test | Client Technical Owner |
| DLV-06 | Implementation Guide | Validate | Document | AC-06.1 Deployment, cutover, rollback, and operations procedures included; AC-06.2 Rollback procedure executed in test | Operations Owner |
| DLV-07 | Training | Validate | Sessions and materials | AC-07.1 Sessions held for reviewers, administrators, and the operations team as listed in the Implementation Guide | Client Project Lead |
| DLV-08 | Production deployment | Transition | Deployed solution | AC-08.1 Deployed using the Implementation Guide; AC-08.2 Go-live verification tests passed | Client Technical Owner |
| DLV-09 | Closeout Presentation and handover | Transition | Presentation | AC-09.1 Hypercare exit criteria met; AC-09.2 Handover record signed by the Operations Owner | Operations Owner |

Table: Deliverables and Acceptance Criteria

CL-02 Acceptance Procedure. On delivery of each deliverable, the Provider notifies the Client's named acceptor. The Client reviews the deliverable against its acceptance criteria within 5 business days and either accepts it or identifies, in writing, each criterion not met. The Provider corrects the identified items and resubmits. A deliverable is deemed accepted if no written response is received within the review period, or when it is used in production.

## 6. Roles & Governance

This section assigns accountability, names the roles on each side, and sets the governance forums.

### 6.1 RACI

Assignments follow the EO RACI baseline; no accountable assignment differs from it.

| Activity | DLD | TL | QA | EQB | Executive Sponsor | Client Project Lead | Client Technical Owner | Operations Owner |
|----------|:---:|:--:|:--:|:---:|:--:|:--:|:--:|:--:|
| Project Plan | A/R | C | C | C | | C | C | C |
| Detailed Design | C | R | C | A | | | C (approves) | |
| Test Plan | C | C | A/R | C | | | C (UAT) | |
| Automation (infrastructure code) | I | A (ENG: R) | C | C | | | I | I |
| Implementation Guide and training | C | A/R (TNR: R) | C | C | | | | I |
| G3 Design Sign-off | | R | | R | | | A | |
| G4 Go/No-Go | R | R | R | | A | | | C |
| Closeout Presentation | A/R | C | C | C | | I | I | I |
| G5 Acceptance & Close | R | | | R | A | | | C |

Table: RACI (DLD Delivery Lead, TL Technical Lead, QA QA Engineer, EQB EO Quarterback, ENG Engineer, TNR Trainer)

### 6.2 Key Roles

The Provider staffs the following roles; the Client provides the roles below at the stated availability.

| Provider Role | Location Type |
|---------------|---------------|
| Delivery Lead | Onshore |
| EO Quarterback | Onshore |
| Technical Lead | Onshore |
| Engineer (cloud and AI) | Offshore |
| QA Engineer | Offshore |
| Trainer | Onshore |

Table: Provider Roles

| Client Role | Responsible For | Availability |
|-------------|-----------------|--------------|
| Executive Sponsor | Priorities, G4 and G5 decisions | Monthly steering |
| Client Project Lead | Coordination and dependency delivery | 8 hours per week |
| Client Technical Owner | Technical decisions, design acceptance, environment access | 8 hours per week |
| Client Security Lead | Security requirements and approvals | 4 hours per week, weeks 3 to 4 |
| Business SME | Business rules, sample documents, UAT execution | 8 hours per week; 24 hours per week in weeks 11 to 12 |
| Operations Owner | Takeover of the running solution | 4 hours per week from week 11 |

Table: Client Roles

AWS is the technology vendor for the services in §2; the Client Technical Owner manages the Client's AWS relationship.

### 6.3 Governance Cadence

The following forums run for the duration of the engagement.

| Forum | Frequency | Participants | Purpose |
|-------|-----------|--------------|---------|
| Status review | Weekly | Delivery Lead, Client Project Lead | Progress, dependencies, risks |
| Release review | Every two weeks during Build | Technical Lead, Client Technical Owner, QA Engineer | Release exit and system test results |
| Steering | Monthly | Executive Sponsor, Account Executive, Delivery Lead, EO Quarterback | Decisions, change requests |

Table: Governance Cadence

## 7. Assumptions & Dependencies

The price and schedule rely on the assumptions and Client dependencies below.

### 7.1 Assumptions

Each assumption is confirmed by the stage shown; an assumption found incorrect is handled under CL-04.

| ID | Assumption | Basis | Confirmed at |
|----|-----------|-------|--------------|
| ASM-01 | The business process, document types, formats, volumes, and retention in §3.2 represent the in-scope workload | BUS-002, TECH-001, TECH-002, TECH-004 not yet answered; SEC-005 is Detailed | Mobilize |
| ASM-02 | Document image quality allows no more than 15% of documents to need human review | TECH-007 not yet answered | G3 |
| ASM-03 | Documents arrive through a shared email inbox and an SFTP batch feed from the ERP system, in addition to the upload API | TECH-005 not yet answered | Mobilize |
| ASM-04 | The ERP/Accounts Payable system accepts extracted data through a documented file import or API | TECH-006 not yet answered | G3 |
| ASM-05 | The Client provides AWS accounts for production, test, and disaster recovery within an existing AWS Organization | TECH-AWS-001, OPS-002 not yet answered | Mobilize |
| ASM-06 | Two approved AWS Regions offer Amazon Textract, Amazon Comprehend, and Amazon Augmented AI, and meet the Client's data residency requirements | TECH-AWS-002 not yet answered | Mobilize |
| ASM-07 | The highest data classification is Confidential, and the applicable compliance frameworks are met by the controls in SC-09 | SEC-001, SEC-002 not yet answered | G3 |
| ASM-08 | The recovery objectives in §3.2 apply | OPS-001 not yet answered | G3 |
| ASM-09 | Infrastructure code is delivered into a Git-based source control and CI/CD platform that the Client already operates | IMPL-001 not yet answered | Mobilize |
| ASM-10 | All document types and business units go live together in week 13, and no external date requires an earlier go-live | IMPL-002, BUS-004 not yet answered | Mobilize |
| ASM-11 | The Client roles in §6.2 are available at the stated hours | IMPL-003 not yet answered | Mobilize |

Table: Assumptions

### 7.2 Client Dependencies

The Client provides the following by the dates shown; impact ratings use the EO 1-to-3 scale.

| ID | Dependency | Client Owner | Needed By | Schedule Impact (1–3) | Cost Impact (1–3) |
|----|-----------|--------------|-----------|:---------------------:|:-----------------:|
| DEP-01 | AWS accounts for production, test, and disaster recovery, with access for Provider engineers | Client Technical Owner | Week 2 | 3 | 2 |
| DEP-02 | AWS usage and the AWS Support plan, paid by the Client (see §8.3) | Client Technical Owner | Week 2 | 3 | 1 |
| DEP-03 | Representative sample documents for each document type, with personal data masked where required | Business SME | Week 3 | 3 | 2 |
| DEP-04 | ERP/Accounts Payable interface documentation and a test import location or endpoint | Client Technical Owner | Week 3 | 3 | 2 |
| DEP-05 | Design and security decisions at G3 | Client Technical Owner, Client Security Lead | Week 4 | 2 | 1 |
| DEP-06 | Source control repository and CI/CD platform access | Client Technical Owner | Week 5 | 1 | 1 |
| DEP-07 | Network connectivity between on-premises sites and AWS for SFTP intake and ERP delivery | Client Technical Owner | Week 7 | 2 | 2 |
| DEP-08 | Shared email inbox and SFTP feed access in test and production | Client Technical Owner | Week 8 | 2 | 1 |
| DEP-09 | AWS service quota increases for Amazon Textract and Amazon Comprehend, requested by the account owner | Client Technical Owner | Week 10 | 2 | 1 |
| DEP-10 | Business SMEs available for UAT | Business SME | Week 11 | 3 | 2 |
| DEP-11 | Reviewers, administrators, and the operations team available for training | Client Project Lead | Week 11 | 2 | 1 |

Table: Client Dependencies

CL-04 Assumptions. The estimate, schedule, and price in this SOW rely on the assumptions listed in Section 7. If an assumption proves incorrect, the Provider raises a change request under CL-03 describing the impact.

CL-05 Client Dependencies. The Client provides the dependencies listed in Section 7 by the stated dates. If a dependency is late or incomplete, the Provider notifies the Client promptly, and affected dates move by at least the length of the delay. Any resulting effort is handled under CL-03. Dependency impact ratings indicate expected severity only and do not limit the change request.

CL-09 Client-Provided Licenses and Access. Licenses, subscriptions, and access listed as Client dependencies are procured and paid for by the Client, unless listed in the Commercial section as provided by the Provider.

## 8. Transition, Commercials & Sign-off

This section sets the go-live decision, hypercare, price, payment, and terms.

### 8.1 Go/No-Go

The G4 decision is taken at the end of week 12 against the following criteria.

- UAT signed off, with open defects within the Test Plan thresholds
- Rollback and failover tested successfully
- Go-live dependencies closed (DEP-07, DEP-08, DEP-09)
- Reviewers, administrators, and the operations team trained
- Cutover and communication plan agreed

### 8.2 Hypercare

Hypercare starts at production go-live in week 13.

CL-10 Hypercare. Hypercare runs for 4 weeks from production go-live, during business hours, [Client Time Zone]. The Provider responds to hypercare incidents within the targets in Section 8. Hypercare covers defects in delivered scope; enhancements are handled under CL-03.

| Severity | Definition | Response Target |
|----------|------------|-----------------|
| 1 | Production unavailable | 1 hour |
| 2 | Major function degraded | 4 hours |
| 3 | Minor issue | 1 business day |

Table: Hypercare Response Targets

### 8.3 Commercials

The engagement is fixed price, invoiced on acceptance of payment milestones.

| Item | Value |
|------|-------|
| Engagement value | USD 111,935 |
| Pricing model | Fixed price |
| Services funding | None |
| Estimated infrastructure (client-paid, not part of engagement value) | USD 60,841 over 3 years (see Infrastructure Costs) |

Table: Commercial Summary

The payment schedule follows the payment milestones in §4.3.

| Payment | Milestone | % | Amount (USD) |
|---------|-----------|--:|-------------:|
| 1 | M-2 Detailed Design approved (G3) | 20 | 22,387.00 |
| 2 | M-3 All releases passed system test | 30 | 33,580.50 |
| 3 | M-4 UAT sign-off and G4 Go | 30 | 33,580.50 |
| 4 | M-6 Hypercare exit and operations takeover | 20 | 22,387.00 |
| | **Total** | **100** | **111,935.00** |

Table: Payment Schedule

Commercial assumptions:

- Prices are in US dollars and exclude applicable taxes.
- Prices are valid for 90 days from the document date.
- AWS usage, AWS Support, and any AWS Marketplace subscriptions are paid by the Client directly to AWS.

### 8.4 Standard Terms

The following standard clauses apply unchanged.

CL-11 Payment Terms. The Provider invoices each payment milestone in Section 8 on its acceptance. Invoices are payable within 30 days.

CL-12 Expenses. Travel and expenses are not included. Pre-approved expenses are invoiced at cost.

CL-03 Change Control. Either party may request a change to scope, schedule, or assumptions. The Provider assesses the impact on effort, schedule, and price within 5 business days and issues a change request. No change is performed until both parties approve the change request in writing. Approved change requests amend this SOW.

CL-07 Targets. Business outcome targets described in this SOW express the intended benefit of the solution. They depend on factors outside the Provider's control and are not acceptance criteria or commitments.

CL-08 Third-Party Products. Third-party and technology vendor products and services are provided under their own terms. The Provider is not responsible for defects in, or changes to, third-party products, but supports the Client in raising issues with the vendor during the engagement.

CL-13 Warranty Period. For 30 days after acceptance of a deliverable, the Provider corrects, at no additional charge, defects that cause the deliverable to not meet its acceptance criteria.

CL-14 Confidentiality and Intellectual Property. Confidentiality and intellectual property are governed by the MSA.

CL-01 Precedence. This Statement of Work is governed by the Master Services Agreement dated [MSA Date] between the Provider and the Client. If this SOW and the MSA conflict, the MSA prevails except where this SOW expressly states otherwise.

### 8.5 Sign-off

Signature by both parties confirms agreement to this Statement of Work.

| | Client | Provider |
|---|--------|----------|
| Name | [Name] | [Name] |
| Title | [Title] | [Title] |
| Signature | | |
| Date | | |

Table: Sign-off
