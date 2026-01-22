# Cloud Study CLI - Todo & Improvements

## Architecture Refactoring (Next Priority)

The goal: Make the framework provider-agnostic while staying focused on AWS + Azure with three question types.

### Data-Driven Exam Metadata
- [ ] Remove hardcoded `EXAM_COLORS` and `EXAM_NAMES` from `models.py`
- [ ] Question packs define their own metadata (name, color, provider, icon)
- [ ] App reads metadata from question pack JSON rather than hardcoded dicts
- [ ] Support provider grouping in UI (AWS exams, Azure exams, etc.)

### Add Lab Question Type
- [x] Define `Lab` dataclass in `models.py` with fields:
  - `title`: Lab name
  - `objective`: What the user should build/achieve
  - `difficulty`: beginner/intermediate/advanced
  - `estimated_time`: How long it takes
  - `services`: AWS services involved
  - `prerequisites`: What's needed before starting
  - `requirements`: List of specific requirements
  - `hints`: Help if stuck (all shown at once)
  - `validation_criteria`: How to verify success
  - `solution_overview`: High-level solution approach
  - `cleanup`: Steps to teardown and avoid charges
- [x] Update `TopicData.from_dict()` to parse `type: "lab"` questions
- [x] Add `run_labs()` function in `quiz.py` (similar to scenarios)
- [x] Add lab display components in `ui.py`
- [x] Add "labs" mode option alongside "quick" and "scenarios"
- [x] Create initial networking labs (VPC, Transit Gateway)

### Azure Support
- [ ] Create `questions/azure/` directory structure
- [ ] Define Azure exam metadata in question pack format
- [ ] Generate initial Azure content (AZ-104 or AZ-900 as starting point)
- [ ] Test that UI correctly displays Azure exams with their own colors

---

## Exam Coverage Roadmap

### AWS Certifications

#### Foundational
- [ ] **Cloud Practitioner (CLF-C02)** - Cloud concepts, AWS services overview, pricing

#### Associate Level
- [x] **Solutions Architect Associate (SAA-C03)** - Core services, basic architectures
- [ ] **Developer Associate (DVA-C02)** - Development, deployment, debugging on AWS
- [ ] **SysOps Administrator Associate (SOA-C02)** - Operations, monitoring, security

#### Professional Level
- [x] **Solutions Architect Professional (SAP-C02)** - Complex architectures, migration, optimization
- [ ] **DevOps Engineer Professional (DOP-C02)** - CI/CD, automation, monitoring, IaC

#### Specialty
- [x] **Advanced Networking Specialty (ANS-C01)** - Hybrid, VPC design, network services
- [x] **Security Specialty (SCS-C02)** - Security controls, encryption, incident response
- [ ] **Data Analytics Specialty (DAS-C01)** - Data lakes, analytics, visualization
- [ ] **Database Specialty (DBS-C01)** - Database design, migration, management
- [ ] **Machine Learning Specialty (MLS-C01)** - ML solutions, SageMaker, AI services
- [ ] **SAP on AWS Specialty (PAS-C01)** - SAP workloads on AWS

---

### Microsoft Azure Certifications

#### Fundamentals
- [ ] **AZ-900: Azure Fundamentals** - Cloud concepts, Azure services, pricing

#### Associate Level
- [ ] **AZ-104: Azure Administrator** - Identity, storage, compute, networking
- [ ] **AZ-204: Azure Developer** - Development, SDKs, APIs, storage, security
- [ ] **AZ-500: Azure Security Engineer** - Identity, platform protection, data security

#### Expert Level
- [ ] **AZ-305: Azure Solutions Architect Expert** - Design identity, data, infrastructure
- [ ] **AZ-400: Azure DevOps Engineer Expert** - CI/CD, source control, compliance

#### Specialty
- [ ] **AZ-700: Azure Network Engineer** - Hybrid networking, connectivity, security
- [ ] **DP-300: Azure Database Administrator** - Data platform, security, HA/DR

---

### Kubernetes Certifications (CNCF)

- [ ] **CKA: Certified Kubernetes Administrator** - Cluster setup, networking, storage, security
- [ ] **CKAD: Certified Kubernetes Application Developer** - Deployment, configuration, observability
- [ ] **CKS: Certified Kubernetes Security Specialist** - Cluster hardening, system hardening, supply chain

---

### HashiCorp Certifications (Future)

- [ ] **Terraform Associate** - IaC concepts, Terraform workflow, state management
- [ ] **Vault Associate** - Secrets management, encryption, access control

---

## Current Content Coverage

### AWS Product Deep Dives (Foundational & Technical)
- [x] **Networking:** Direct Connect, Transit Gateway, CloudFront, VPC, Route 53, PrivateLink, IPv6
- [x] **Security:** KMS, IAM, Organizations, CloudTrail, Config, Security Hub, Cognito, GuardDuty, WAF
- [x] **Data:** DynamoDB, RDS/Aurora, S3

### AWS Architectural Scenarios (Exam & Real-World)
- [x] Disaster Recovery (Pilot Light, Warm Standby, Active-Active)
- [x] Hybrid Cloud & Connectivity
- [x] Multi-Account Strategy & Landing Zones
- [x] Cost Optimization
- [x] Migration (6 Rs)
- [x] Data Lake Architecture
- [x] Serverless Patterns
- [x] Deployment Strategies (Blue/Green, Canary, Rolling, CI/CD)
- [x] Operational Excellence (CloudWatch, X-Ray, Automation)
- [x] Performance Optimization (Caching, Global Accelerator, Placement Groups)
- [x] Migration Assessment & Planning (Migration Hub, TCO, Wave Planning)
- [x] Application Integration (SQS, SNS, EventBridge, Step Functions)
- [x] Tagging & Cost Visibility (Cost Allocation, Budgets, Anomaly Detection)

---

## Content Backlog by Platform

### AWS (Priority: High)
- [ ] **Cloud Practitioner:** Cloud concepts, AWS value proposition, pricing models, support plans
- [ ] **Developer Associate:** Lambda deep dive, API Gateway, DynamoDB for devs, X-Ray, SAM/CDK
- [ ] **SysOps Associate:** CloudWatch in depth, Systems Manager, patch management, backup strategies
- [ ] **DevOps Professional:** CodePipeline/CodeBuild/CodeDeploy advanced, CloudFormation advanced, ECS/EKS CI/CD
- [ ] **Data Analytics:** Kinesis deep dive, EMR, Redshift, OpenSearch, QuickSight, data pipelines
- [ ] **Database Specialty:** RDS deep dive, Aurora advanced, DynamoDB advanced, Neptune, DocumentDB, migration patterns
- [ ] **Machine Learning:** SageMaker, Rekognition, Comprehend, Lex, Polly, ML workflows

### Azure (Priority: Medium)
- [ ] **Fundamentals:** Azure regions, resource groups, subscriptions, Azure AD basics, pricing
- [ ] **Compute:** VMs, App Service, Functions, Container Instances, AKS basics
- [ ] **Storage:** Blob storage, Files, Queues, Tables, Data Lake Storage
- [ ] **Networking:** VNet, Load Balancer, Application Gateway, VPN Gateway, ExpressRoute
- [ ] **Identity:** Azure AD, RBAC, Managed Identities, Conditional Access
- [ ] **Security:** Key Vault, Defender for Cloud, Sentinel, NSGs, Firewall
- [ ] **Data:** Azure SQL, Cosmos DB, Synapse Analytics
- [ ] **DevOps:** Azure DevOps, Repos, Pipelines, Boards, Artifacts

### Kubernetes (Priority: Medium)
- [ ] **Core Concepts:** Pods, Deployments, Services, ConfigMaps, Secrets
- [ ] **Workloads:** ReplicaSets, DaemonSets, StatefulSets, Jobs, CronJobs
- [ ] **Networking:** Services (ClusterIP, NodePort, LoadBalancer), Ingress, Network Policies
- [ ] **Storage:** Volumes, PersistentVolumes, PersistentVolumeClaims, StorageClasses
- [ ] **Configuration:** Resource limits, probes, affinities, taints/tolerations
- [ ] **Security:** RBAC, ServiceAccounts, SecurityContexts, NetworkPolicies, Pod Security
- [ ] **Administration:** kubeadm, etcd backup/restore, cluster upgrades, troubleshooting
- [ ] **Observability:** Logging, metrics, Prometheus, Grafana patterns

### HashiCorp (Priority: Low)
- [ ] **Terraform:** Providers, resources, modules, state, workspaces, backends
- [ ] **Vault:** Secrets engines, auth methods, policies, dynamic secrets

---

## Features

### Completed
- [x] Progress tracking (save scores to JSON)
- [x] Spaced repetition (prioritize due questions)
- [x] Random mix mode (all topics)
- [x] Browse by exam with mix option
- [x] Settings menu with persistence
- [x] AI-reviewed architect responses (OpenAI)
- [x] Test OpenAI API key in settings
- [x] Progress bar during quiz
- [x] Question count per topic in menu
- [x] Keyboard shortcuts (n=next, q=quit, r=reveal)
- [x] ASCII art logo
- [x] Dark/light theme toggle

### Backlog
- [ ] Timed mode (countdown per question, simulate exam pressure)
- [ ] Review mode (show answer immediately, no scoring)
- [ ] Question tagging (e.g., "tricky", "memorize") - requires schema change
- [ ] Search questions by keyword
- [ ] Filter by difficulty level - requires schema change
- [ ] Reset progress option in settings

---

## Technical Improvements

### Backlog
- [ ] Add unit tests for quiz logic
- [ ] Validate JSON files on startup (jsonschema)
- [ ] CLI flags: `--topic`, `--mode`, `--count` to skip menus
- [ ] Package as installable CLI (`pip install aws-study`)
- [x] Strict type hints (mypy compatible)
- [ ] Add logging for debugging

---

## Long Term Ideas

### Platform & Distribution
- [ ] Web UI version (Flask/FastAPI + HTMX)
- [ ] Mobile-friendly PWA
- [ ] Package as installable CLI (`pip install cloud-study`)
- [ ] Community question packs (GitHub repo)
- [ ] Import questions from markdown files

### Learning Features
- [ ] AI explanations for wrong quick-question answers
- [ ] Flashcard mode for limits/defaults memorization
- [ ] Lab ideas/suggestions per topic (hands-on practice recommendations)
- [ ] Link questions to official documentation (AWS, Azure, K8s)
- [ ] Cross-platform concept mapping (e.g., "S3 vs Azure Blob vs MinIO")
- [ ] Study plans by exam with estimated completion time
- [ ] Weak area identification and targeted practice

### Content & Community
- [ ] Question contribution workflow (PR-based)
- [ ] Difficulty ratings from user feedback
- [ ] Question versioning for exam updates
- [ ] Multi-language support (i18n)
