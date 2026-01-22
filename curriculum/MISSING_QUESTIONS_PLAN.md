# Missing Questions Plan

Generated from coverage analysis. Each task can be assigned to an agent or tackled individually.

**Last Updated:** 2026-01-19

---

## Summary

| Exam | Coverage | Missing Topics | Estimated Questions Needed |
|------|----------|----------------|---------------------------|
| ANS-C01 | 88% (38/43) | 10 | ~50-60 |
| SCS-C02 | 80% (32/40) | 11 | ~55-65 |
| SAP-C02 | 31% (17/55) | 38 | ~190-230 |
| SAA-C03 | 33% (16/48) | 32 | ~160-200 |
| SOA-C02 | 73% (40/55) | 16 | ~80-100 |
| DEA-C01 | 46% (18/39) | 24 | ~120-150 |

**Total Estimated: ~650-800 new questions needed**

### Priority Order (by exam importance & gap size)
1. **SAP-C02** - Professional cert, largest gap (31%)
2. **SAA-C03** - Popular cert, large gap (33%)
3. **DEA-C01** - Newer cert, significant gap (46%)
4. **SOA-C02** - Associate cert, moderate gap (73%)
5. **SCS-C02** - Specialty cert, good coverage (80%)
6. **ANS-C01** - Specialty cert, near complete (88%)

---

## ANS-C01: Advanced Networking Specialty

**Current Coverage: 88% (38/43 services)**

### Task ANS-1: Load Balancing Fundamentals
**Priority: HIGH** | **Estimate: 15-20 questions**

Missing: ALB, NLB specific questions (GWLB is covered)

Create questions covering:
- [ ] ALB vs NLB use cases and differences
- [ ] ALB routing rules (path-based, host-based, header-based)
- [ ] ALB authentication integration (Cognito, OIDC)
- [ ] NLB static IPs and PrivateLink integration
- [ ] NLB TCP/UDP/TLS listeners
- [ ] Cross-zone load balancing behavior
- [ ] Connection draining / deregistration delay
- [ ] Health check configuration differences
- [ ] Sticky sessions (ALB vs NLB)
- [ ] Scenario: Choosing between ALB/NLB/GWLB

**File:** `questions/networking/load_balancing.json` (enhance existing)

---

### Task ANS-2: IP Addressing & CIDR
**Priority: HIGH** | **Estimate: 8-10 questions**

Missing: CIDR planning, Elastic IP

Create questions covering:
- [ ] CIDR notation and subnet calculations
- [ ] VPC CIDR restrictions (/16 to /28)
- [ ] Secondary CIDR blocks
- [ ] Elastic IP allocation and limits
- [ ] Elastic IP association (EC2, NAT GW, NLB)
- [ ] Elastic IP costs (attached vs unattached)
- [ ] IPv4 exhaustion strategies
- [ ] BYOIP (Bring Your Own IP)
- [ ] Scenario: CIDR planning for multi-VPC architecture

**File:** `questions/networking/ip_addressing.json` (new file)

---

### Task ANS-3: Cloud WAN
**Priority: MEDIUM** | **Estimate: 8-10 questions**

Missing: AWS Cloud WAN (newer service)

Create questions covering:
- [ ] Cloud WAN vs Transit Gateway
- [ ] Global network concepts
- [ ] Core network and segments
- [ ] Attachments (VPC, VPN, Direct Connect)
- [ ] Network policies
- [ ] Route tables in Cloud WAN
- [ ] Use cases for Cloud WAN
- [ ] Scenario: Global enterprise network with Cloud WAN

**File:** `questions/networking/cloud_wan.json` (new file)

---

### Task ANS-4: Client VPN
**Priority: MEDIUM** | **Estimate: 8-10 questions**

Missing: AWS Client VPN

Create questions covering:
- [ ] Client VPN vs Site-to-Site VPN
- [ ] Client VPN endpoint configuration
- [ ] Authentication options (AD, SAML, mutual TLS)
- [ ] Authorization rules
- [ ] Split-tunnel vs full-tunnel
- [ ] Client VPN routes and target networks
- [ ] Connection logging
- [ ] Scenario: Remote workforce VPN access

**File:** `questions/networking/client_vpn.json` (new file)

---

### Task ANS-5: VPN CloudHub
**Priority: LOW** | **Estimate: 4-5 questions**

Missing: AWS VPN CloudHub

Create questions covering:
- [ ] VPN CloudHub architecture
- [ ] Hub-and-spoke VPN topology
- [ ] BGP routing with CloudHub
- [ ] Use cases (branch office connectivity)
- [ ] Limitations and alternatives

**File:** `questions/networking/site_to_site_vpn.json` (enhance existing)

---

### Task ANS-6: Resource Sharing
**Priority: MEDIUM** | **Estimate: 6-8 questions**

Missing: AWS RAM, Hybrid DNS (tagging issue)

Create questions covering:
- [ ] AWS RAM basics and shareable resources
- [ ] Sharing Transit Gateway across accounts
- [ ] Sharing subnets (VPC sharing)
- [ ] Sharing Route 53 Resolver rules
- [ ] RAM vs cross-account IAM roles
- [ ] Scenario: Multi-account network resource sharing

**File:** `questions/networking/resource_sharing.json` (new file)

---

### Task ANS-7: Network Access Analyzer
**Priority: MEDIUM** | **Estimate: 5-6 questions**

Missing: VPC Network Access Analyzer

Create questions covering:
- [ ] Network Access Analyzer vs Reachability Analyzer
- [ ] Access scopes and findings
- [ ] Identifying unintended network access
- [ ] Trusted network paths
- [ ] Use cases for compliance

**File:** `questions/networking/network_troubleshooting.json` (enhance existing)

---

## SCS-C02: Security Specialty

**Current Coverage: 80% (32/40 services)**

### Task SCS-1: Identity & Federation
**Priority: HIGH** | **Estimate: 15-18 questions**

Missing: SCPs, Directory Service, SSO (IAM Identity Center), Resource Policies

Create questions covering:
- [ ] Service Control Policies (SCPs) syntax and evaluation
- [ ] SCP inheritance in Organizations
- [ ] SCP deny vs allow strategies
- [ ] AWS Directory Service options (Managed AD, AD Connector, Simple AD)
- [ ] Directory Service trust relationships
- [ ] IAM Identity Center (formerly SSO)
- [ ] Permission sets and access
- [ ] SAML vs OIDC federation
- [ ] Resource-based policies vs identity-based
- [ ] Cross-account resource access patterns
- [ ] Scenario: Enterprise identity federation

**File:** `questions/security/identity_federation.json` (new file)

---

### Task SCS-2: Data Protection Encryption
**Priority: HIGH** | **Estimate: 10-12 questions**

Missing: Parameter Store, EBS Encryption

Create questions covering:
- [ ] Parameter Store vs Secrets Manager
- [ ] Parameter Store tiers (Standard, Advanced)
- [ ] Parameter Store encryption with KMS
- [ ] Parameter policies and expiration
- [ ] EBS encryption default settings
- [ ] EBS encryption with custom KMS keys
- [ ] Encrypted AMI sharing
- [ ] Encrypting unencrypted volumes
- [ ] Cross-account encrypted snapshot sharing
- [ ] Scenario: Data-at-rest encryption strategy

**File:** `questions/security/encryption.json` (new file)

---

### Task SCS-3: Governance Services
**Priority: MEDIUM** | **Estimate: 12-15 questions**

Missing: Config Rules, Service Catalog, License Manager, Trusted Advisor

Create questions covering:
- [ ] AWS Config managed rules vs custom rules
- [ ] Config remediation actions
- [ ] Config aggregators
- [ ] Conformance packs
- [ ] Service Catalog portfolios and products
- [ ] Service Catalog launch constraints
- [ ] License Manager tracking
- [ ] License configurations
- [ ] Trusted Advisor checks categories
- [ ] Trusted Advisor vs Security Hub
- [ ] Scenario: Compliance automation

**File:** `questions/security/governance.json` (new file)

---

### Task SCS-4: Lambda Security
**Priority: MEDIUM** | **Estimate: 6-8 questions**

Missing: Lambda (security context)

Create questions covering:
- [ ] Lambda execution role permissions
- [ ] Lambda resource-based policies
- [ ] Lambda VPC access and security
- [ ] Lambda environment variable encryption
- [ ] Lambda code signing
- [ ] Lambda Provisioned Concurrency security
- [ ] Scenario: Secure serverless architecture

**File:** `questions/security/lambda_security.json` (new file)

---

## SAP-C02: Solutions Architect Professional

**Current Coverage: 31% (17/55 services)**

### Task SAP-1: Organizational Complexity
**Priority: HIGH** | **Estimate: 35-45 questions**

Missing services:
- [ ] SCPs - Service Control Policies syntax, inheritance, deny strategies
- [ ] AWS RAM - Resource sharing across accounts
- [ ] Service Catalog - Portfolios, products, launch constraints
- [ ] Multi-Account Strategy - Account structure patterns
- [ ] Landing Zone - Control Tower, Account Factory
- [ ] Cross-Account Access - IAM roles, resource-based policies
- [ ] Tagging Strategies - Cost allocation, automation

**Files:**
- `questions/architect/multi_account_strategy.json` (enhance)
- `questions/architect/organizational_governance.json` (new)

---

### Task SAP-2: Compute & Containers
**Priority: HIGH** | **Estimate: 30-40 questions**

Missing services:
- [ ] EC2 - Instance types, placement groups, Dedicated Hosts
- [ ] ECS - Task definitions, services, capacity providers
- [ ] EKS - Node groups, Fargate profiles, IRSA
- [ ] Lambda - Concurrency, layers, destinations
- [ ] Batch - Job queues, compute environments

**Files:**
- `questions/architect/compute.json` (enhance)
- `questions/architect/containers.json` (new)

---

### Task SAP-3: Database Services
**Priority: HIGH** | **Estimate: 25-30 questions**

Missing services:
- [ ] Aurora - Global database, Serverless v2, cloning
- [ ] DynamoDB - GSI/LSI, DAX, streams, global tables
- [ ] ElastiCache - Redis vs Memcached, cluster mode

**Files:**
- `questions/architect/database_architecture.json` (new)

---

### Task SAP-4: Application Integration
**Priority: HIGH** | **Estimate: 25-30 questions**

Missing services:
- [ ] SQS - Standard vs FIFO, dead letter queues
- [ ] SNS - Topics, subscriptions, filtering
- [ ] EventBridge - Rules, event buses, schemas
- [ ] Step Functions - Standard vs Express, state types
- [ ] API Gateway - REST vs HTTP, WebSocket
- [ ] AppSync - GraphQL, resolvers, real-time

**Files:**
- `questions/architect/application_integration.json` (enhance)
- `questions/architect/api_design.json` (new)

---

### Task SAP-5: Migration & Transfer
**Priority: HIGH** | **Estimate: 25-30 questions**

Missing services:
- [ ] Migration Hub - Discovery, tracking
- [ ] Application Discovery - Agent vs agentless
- [ ] Server Migration Service (deprecated, but on exam)
- [ ] DMS - Homogeneous vs heterogeneous, CDC
- [ ] DataSync - Agent, tasks, locations
- [ ] Transfer Family - SFTP, FTPS, FTP
- [ ] Snow Family - Snowball, Snowcone, Snowmobile
- [ ] VM Import/Export - Image conversion

**Files:**
- `questions/architect/migration_services.json` (new)

---

### Task SAP-6: Cost Optimization
**Priority: MEDIUM** | **Estimate: 20-25 questions**

Missing services:
- [ ] Compute Optimizer - Recommendations
- [ ] Spot Instances - Interruption handling, Spot Fleet
- [ ] Reserved Instances - Convertible vs Standard
- [ ] Savings Plans - Compute vs EC2
- [ ] Cost Explorer - Analysis, forecasting
- [ ] Budgets - Alerts, actions
- [ ] Trusted Advisor - Cost checks
- [ ] Right-sizing - Tools and patterns

**Files:**
- `questions/architect/cost_optimization.json` (enhance)

---

## SAA-C03: Solutions Architect Associate

**Current Coverage: 33% (16/48 services)**

### Task SAA-1: Security Architecture
**Priority: HIGH** | **Estimate: 30-35 questions**

Missing services:
- [ ] IAM Policies - Policy evaluation, boundaries
- [ ] IAM Roles - Service roles, cross-account
- [ ] SCPs - Organization-wide guardrails
- [ ] Secrets Manager - Rotation, cross-account
- [ ] ACM - Certificate management
- [ ] WAF - Rules, managed rule groups
- [ ] Shield - Standard vs Advanced
- [ ] Cognito - User pools, identity pools

**Files:**
- `questions/associate/secure_access.json` (enhance)
- `questions/associate/secure_workloads.json` (enhance)

---

### Task SAA-2: Resilient Architecture
**Priority: HIGH** | **Estimate: 35-40 questions**

Missing services:
- [ ] EC2 - Placement, hibernation, fleet
- [ ] Auto Scaling - Policies, lifecycle hooks
- [ ] Aurora - Read replicas, failover
- [ ] EBS - Snapshots, encryption
- [ ] EFS - Performance modes, lifecycle
- [ ] SQS - Visibility timeout, long polling
- [ ] SNS - Fan-out patterns
- [ ] Backup - Plans, vaults, cross-region

**Files:**
- `questions/associate/high_availability.json` (enhance)
- `questions/associate/database_solutions.json` (enhance)
- `questions/associate/storage_solutions.json` (enhance)

---

### Task SAA-3: High Performance
**Priority: HIGH** | **Estimate: 25-30 questions**

Missing services:
- [ ] EC2 Instance Types - Compute, memory, storage optimized
- [ ] EBS Volume Types - gp3, io2, st1, sc1 use cases
- [ ] S3 Storage Classes - Intelligent-Tiering, Glacier tiers
- [ ] S3 Transfer Acceleration - When to use
- [ ] DAX - DynamoDB accelerator
- [ ] Kinesis - Streams for real-time

**Files:**
- `questions/associate/compute_solutions.json` (enhance)
- `questions/associate/storage_solutions.json` (enhance)

---

### Task SAA-4: Cost Optimization
**Priority: MEDIUM** | **Estimate: 20-25 questions**

Missing services:
- [ ] Spot Instances - Use cases, interruption handling
- [ ] Reserved Instances - Payment options
- [ ] Savings Plans - Flexibility vs discount
- [ ] S3 Lifecycle - Transitions, expiration
- [ ] Cost Explorer - Reports, recommendations
- [ ] Budgets - Alerts
- [ ] Trusted Advisor - Checks

**Files:**
- `questions/associate/cost_optimization.json` (enhance)

---

## SOA-C02: SysOps Administrator Associate

**Current Coverage: 73% (40/55 services)**

### Task SOA-1: Observability
**Priority: HIGH** | **Estimate: 15-20 questions**

Missing services:
- [ ] X-Ray - Tracing, sampling, groups
- [ ] CloudWatch Synthetics - Canaries

**Files:**
- `questions/cloudops/observability.json` (new)

---

### Task SOA-2: Reliability
**Priority: HIGH** | **Estimate: 20-25 questions**

Missing services:
- [ ] ELB Health Checks - Types, thresholds
- [ ] Aurora - Cluster management, cloning
- [ ] Snapshots - EBS, RDS, cross-region copy

**Files:**
- `questions/cloudops/reliability.json` (new)

---

### Task SOA-3: Deployment Automation
**Priority: HIGH** | **Estimate: 25-30 questions**

Missing services:
- [ ] OpsWorks - Stacks, layers, apps
- [ ] Elastic Beanstalk - Deployment policies, worker tiers
- [ ] CodePipeline - Stages, actions, approvals
- [ ] CodeDeploy - Deployment types, hooks

**Files:**
- `questions/cloudops/deployment.json` (new)

---

### Task SOA-4: Governance
**Priority: MEDIUM** | **Estimate: 15-20 questions**

Missing services:
- [ ] Config Rules - Managed vs custom, remediation
- [ ] Trusted Advisor - Categories, checks

**Files:**
- `questions/cloudops/governance.json` (new)

---

### Task SOA-5: Cost & Performance
**Priority: MEDIUM** | **Estimate: 15-20 questions**

Missing services:
- [ ] Cost Explorer - Analysis, reports
- [ ] Budgets - Types, actions
- [ ] EBS Optimization - IOPS, throughput
- [ ] Right-sizing - EC2, RDS
- [ ] Spot Instances - SysOps perspective

**Files:**
- `questions/cloudops/cost_performance.json` (new)

---

## DEA-C01: Data Engineer Associate

**Current Coverage: 46% (18/39 services)**

### Task DEA-1: Streaming & Ingestion
**Priority: HIGH** | **Estimate: 40-50 questions**

Missing services:
- [ ] Kinesis Data Streams - Shards, consumers, scaling
- [ ] Kinesis Data Firehose - Destinations, transformations
- [ ] Kinesis Data Analytics - SQL, Flink applications
- [ ] MSK - Kafka clusters, connectors
- [ ] AppFlow - Sources, flows, triggers
- [ ] DMS - Tasks, endpoints, validation

**Files:**
- `questions/data_engineer/streaming.json` (new)
- `questions/data_engineer/ingestion_transformation.json` (enhance)

---

### Task DEA-2: ETL & Processing
**Priority: HIGH** | **Estimate: 35-45 questions**

Missing services:
- [ ] Glue - Jobs, workflows, triggers
- [ ] Glue Crawlers - Classifiers, scheduling
- [ ] Glue ETL - PySpark, transformations
- [ ] Glue Data Catalog - Tables, partitions
- [ ] EMR - Clusters, steps, EMRFS
- [ ] Step Functions - ETL orchestration
- [ ] Lambda - Data processing patterns

**Files:**
- `questions/data_engineer/etl_processing.json` (new)

---

### Task DEA-3: Data Stores
**Priority: HIGH** | **Estimate: 30-35 questions**

Missing services:
- [ ] Lake Formation - Data lake, permissions
- [ ] Aurora - Analytics, zero-ETL
- [ ] Redshift - Clusters, Spectrum, Serverless
- [ ] DocumentDB - MongoDB compatibility
- [ ] OpenSearch - Domains, indexing, queries

**Files:**
- `questions/data_engineer/data_stores.json` (enhance)
- `questions/data_engineer/analytics_stores.json` (new)

---

### Task DEA-4: Operations
**Priority: MEDIUM** | **Estimate: 15-20 questions**

Missing services:
- [ ] MWAA - Airflow, DAGs, operators
- [ ] DataSync - Agent, tasks, filtering
- [ ] Transfer Family - Workflows, identity providers

**Files:**
- `questions/data_engineer/operations_support.json` (enhance)

---

### Task DEA-5: Governance & Security
**Priority: MEDIUM** | **Estimate: 15-20 questions**

Missing services:
- [ ] Lake Formation Permissions - Row/column level
- [ ] Glue Data Catalog Security - Resource policies

**Files:**
- `questions/data_engineer/security_governance.json` (enhance)

---

## Execution Plan

### Phase 1: Professional & Associate Core (Week 1-3)
Focus on the exams with largest gaps first.

| Task | Exam | Topic | Est. Questions | Agent Slot |
|------|------|-------|----------------|------------|
| SAP-1 | SAP-C02 | Organizational Complexity | 40 | [ ] |
| SAP-2 | SAP-C02 | Compute & Containers | 35 | [ ] |
| SAA-1 | SAA-C03 | Security Architecture | 32 | [ ] |
| SAA-2 | SAA-C03 | Resilient Architecture | 38 | [ ] |

### Phase 2: Data & Operations (Week 4-5)
Focus on Data Engineer and SysOps gaps.

| Task | Exam | Topic | Est. Questions | Agent Slot |
|------|------|-------|----------------|------------|
| DEA-1 | DEA-C01 | Streaming & Ingestion | 45 | [ ] |
| DEA-2 | DEA-C01 | ETL & Processing | 40 | [ ] |
| DEA-3 | DEA-C01 | Data Stores | 32 | [ ] |
| SOA-3 | SOA-C02 | Deployment Automation | 28 | [ ] |
| SOA-5 | SOA-C02 | Cost & Performance | 18 | [ ] |

### Phase 3: Architect & Associate Completion (Week 6-7)
Complete remaining SAP and SAA gaps.

| Task | Exam | Topic | Est. Questions | Agent Slot |
|------|------|-------|----------------|------------|
| SAP-3 | SAP-C02 | Database Services | 28 | [ ] |
| SAP-4 | SAP-C02 | Application Integration | 28 | [ ] |
| SAP-5 | SAP-C02 | Migration & Transfer | 28 | [ ] |
| SAP-6 | SAP-C02 | Cost Optimization | 22 | [ ] |
| SAA-3 | SAA-C03 | High Performance | 28 | [ ] |
| SAA-4 | SAA-C03 | Cost Optimization | 22 | [ ] |

### Phase 4: Specialty Completion (Week 8)
Polish up the specialty exams.

| Task | Exam | Topic | Est. Questions | Agent Slot |
|------|------|-------|----------------|------------|
| ANS-1 | ANS-C01 | Load Balancing | 18 | [ ] |
| ANS-2 | ANS-C01 | IP Addressing & CIDR | 10 | [ ] |
| ANS-3 | ANS-C01 | Cloud WAN | 10 | [ ] |
| ANS-4 | ANS-C01 | Client VPN | 10 | [ ] |
| SCS-1 | SCS-C02 | Identity & Federation | 18 | [ ] |
| SCS-2 | SCS-C02 | Data Protection | 12 | [ ] |
| SCS-3 | SCS-C02 | Governance Services | 15 | [ ] |

### Phase 5: Remaining Gaps (Week 9-10)
Complete all remaining low-priority items.

| Task | Exam | Topic | Est. Questions | Agent Slot |
|------|------|-------|----------------|------------|
| ANS-5 | ANS-C01 | VPN CloudHub | 5 | [ ] |
| ANS-6 | ANS-C01 | Resource Sharing | 8 | [ ] |
| ANS-7 | ANS-C01 | Network Access Analyzer | 6 | [ ] |
| SCS-4 | SCS-C02 | Lambda Security | 8 | [ ] |
| SOA-1 | SOA-C02 | Observability | 18 | [ ] |
| SOA-2 | SOA-C02 | Reliability | 24 | [ ] |
| SOA-4 | SOA-C02 | Governance | 18 | [ ] |
| DEA-4 | DEA-C01 | Operations | 18 | [ ] |
| DEA-5 | DEA-C01 | Governance & Security | 18 | [ ] |

---

## Task Assignment Template

When assigning a task to an agent, copy and customize this prompt:

---

### Quick Task Assignment (for simple topics)

```
Create AWS certification questions for [TASK_ID]: [TOPIC_NAME]

EXAM: [EXAM_CODE]
DOMAIN: [DOMAIN_NAME]
FILE: [FILE_PATH]

Create questions covering these services/topics:
- [SERVICE_1]
- [SERVICE_2]
- [SERVICE_3]

Requirements:
- ~70% quick questions (multiple choice, 4 options)
- ~30% scenario questions (situation → requirements → solution)
- All questions must include tags: { exams: ["EXAM_CODE"], services: ["SERVICE"], domains: { "EXAM_CODE": "domain_X" }}
- Detailed explanations that teach, not just state the answer
- Mix difficulty: 40% foundational, 40% intermediate, 20% advanced

Reference: questions/networking/vpc.json for JSON structure
```

---

### Full Task Assignment (for complex topics)

```markdown
# Task: [TASK_ID] - [TOPIC_NAME]

## Context
You are creating AWS certification exam questions for the [EXAM_CODE] exam.
This task covers [DOMAIN_NAME] ([WEIGHT]% of exam).

## Target File
`[FILE_PATH]`

## Services to Cover
Create questions for each service (estimates in parentheses):

1. **[SERVICE_1]** (~X questions)
   - Key concept 1
   - Key concept 2
   - Key concept 3

2. **[SERVICE_2]** (~X questions)
   - Key concept 1
   - Key concept 2

[Continue for all services...]

## Question Format

### Quick Question Structure
```json
{
  "type": "quick",
  "question": "Clear, unambiguous question text?",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "answer": 0,  // 0-indexed correct answer
  "explanation": "Detailed explanation of WHY the answer is correct and why others are wrong.",
  "tags": {
    "exams": ["EXAM_CODE"],
    "services": ["Service Name"],
    "domains": { "EXAM_CODE": "domain_X" }
  }
}
```

### Scenario Question Structure
```json
{
  "type": "scenario",
  "situation": "A company is [realistic business context with constraints]...",
  "requirements": [
    "Requirement 1 (technical constraint)",
    "Requirement 2 (business constraint)",
    "Requirement 3 (operational constraint)"
  ],
  "solution": "Use [Service] with [Configuration]. This works because...",
  "key_points": [
    "Key decision factor 1",
    "Key decision factor 2",
    "Why alternatives don't fit"
  ],
  "tags": {
    "exams": ["EXAM_CODE"],
    "services": ["Service1", "Service2"],
    "domains": { "EXAM_CODE": "domain_X" }
  }
}
```

## Quality Guidelines

### DO:
- Test understanding, not memorization
- Include real-world constraints (cost, time, compliance)
- Cover limits, quotas, and edge cases
- Explain why wrong answers are wrong
- Use "most appropriate" or "best" when multiple options could work
- Include scenario-based questions for professional exams

### DON'T:
- Use "always" or "never" in questions
- Make the longest answer always correct
- Include joke or obviously wrong options
- Repeat the same question pattern
- Test obscure features not relevant to the exam

## Validation Checklist
After completing, verify:
- [ ] JSON is valid (no trailing commas, proper escaping)
- [ ] All questions have complete tags
- [ ] Explanations provide learning value
- [ ] Answer indices are correct (0-indexed)
- [ ] No duplicate questions
- [ ] Mix of difficulty levels
```

---

### Batch Assignment (for delegating to multiple agents)

When assigning multiple tasks at once, use this format:

```
## Agent Assignment Batch

Date: [DATE]
Total Tasks: [N]

| Agent | Task ID | Exam | Topic | Questions | Status |
|-------|---------|------|-------|-----------|--------|
| Agent 1 | SAP-1 | SAP-C02 | Organizational Complexity | 40 | [ ] |
| Agent 2 | SAP-2 | SAP-C02 | Compute & Containers | 35 | [ ] |
| Agent 3 | SAA-1 | SAA-C03 | Security Architecture | 32 | [ ] |

### Instructions for All Agents

1. Read `curriculum/MISSING_QUESTIONS_PLAN.md` for full task details
2. Reference `questions/networking/vpc.json` for proper JSON structure
3. Run `python scripts/coverage_analysis.py --exam [CODE]` before and after
4. Create new files in appropriate directory under `questions/`
5. Report completion status and any issues

### Coordination
- [Primary coordinator contact]
- Daily standup: [Time/method]
- Deadline: [Date]
```

---

## Validation Checklist

After completing each task:

### Pre-submission
- [ ] JSON is valid: `python -m json.tool [file.json] > /dev/null`
- [ ] Questions load in app: `python src/main.py` (select topic)
- [ ] Tags include correct exam codes (e.g., "SAP-C02", not "SAP")
- [ ] Tags include relevant services (exact names)
- [ ] Tags include domain mapping (e.g., `"SAP-C02": "domain_1"`)
- [ ] Answer indices are 0-based and correct
- [ ] Explanations teach, not just state the answer
- [ ] No duplicate questions

### Post-submission
- [ ] Run coverage analysis: `python scripts/coverage_analysis.py --exam [CODE]`
- [ ] Verify missing topics reduced
- [ ] Review at least 3 questions for accuracy
- [ ] Update MISSING_QUESTIONS_PLAN.md (mark task complete)

### Quality Spot-Check (sample 5 questions)
- [ ] Question is unambiguous
- [ ] All 4 options are plausible
- [ ] Explanation covers all options
- [ ] Difficulty is appropriate for exam
- [ ] Real-world relevance

---

## Progress Tracking

Use this section to track completion:

| Task | Status | Assigned To | Questions Added | Date Completed |
|------|--------|-------------|-----------------|----------------|
| SAP-1 | ⏳ Pending | - | 0 | - |
| SAP-2 | ⏳ Pending | - | 0 | - |
| SAP-3 | ⏳ Pending | - | 0 | - |
| SAP-4 | ⏳ Pending | - | 0 | - |
| SAP-5 | ⏳ Pending | - | 0 | - |
| SAP-6 | ⏳ Pending | - | 0 | - |
| SAA-1 | ⏳ Pending | - | 0 | - |
| SAA-2 | ⏳ Pending | - | 0 | - |
| SAA-3 | ⏳ Pending | - | 0 | - |
| SAA-4 | ⏳ Pending | - | 0 | - |
| SOA-1 | ⏳ Pending | - | 0 | - |
| SOA-2 | ⏳ Pending | - | 0 | - |
| SOA-3 | ⏳ Pending | - | 0 | - |
| SOA-4 | ⏳ Pending | - | 0 | - |
| SOA-5 | ⏳ Pending | - | 0 | - |
| DEA-1 | ⏳ Pending | - | 0 | - |
| DEA-2 | ⏳ Pending | - | 0 | - |
| DEA-3 | ⏳ Pending | - | 0 | - |
| DEA-4 | ⏳ Pending | - | 0 | - |
| DEA-5 | ⏳ Pending | - | 0 | - |
| ANS-1 | ⏳ Pending | - | 0 | - |
| ANS-2 | ⏳ Pending | - | 0 | - |
| ANS-3 | ⏳ Pending | - | 0 | - |
| ANS-4 | ⏳ Pending | - | 0 | - |
| ANS-5 | ⏳ Pending | - | 0 | - |
| ANS-6 | ⏳ Pending | - | 0 | - |
| ANS-7 | ⏳ Pending | - | 0 | - |
| SCS-1 | ⏳ Pending | - | 0 | - |
| SCS-2 | ⏳ Pending | - | 0 | - |
| SCS-3 | ⏳ Pending | - | 0 | - |
| SCS-4 | ⏳ Pending | - | 0 | - |

**Legend:** ⏳ Pending | 🔄 In Progress | ✅ Complete | ❌ Blocked
