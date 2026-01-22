# Task Checklist

Pick any unchecked task, complete it, then mark it `[x]`.

---

## SAP-C02: Solutions Architect Professional (31% coverage)

### [x] SAP-1: Organizational Complexity (~40 questions)
**File:** `questions/architect/organizational_governance.json` (create new)
**Domain:** domain_1 (Design for Organizational Complexity - 26%)
**Services:** SCPs, AWS RAM, Service Catalog, Multi-Account Strategy, Landing Zone, Cross-Account Access, Tagging Strategies
**Topics:**
- SCP syntax, inheritance, deny vs allow strategies
- AWS RAM resource sharing patterns
- Service Catalog portfolios and launch constraints
- Multi-account patterns (OU structure, account types)
- Control Tower and Account Factory
- Cross-account IAM roles vs resource policies
- Tagging for cost allocation and automation

---

### [x] SAP-2: Compute & Containers (~35 questions)
**File:** `questions/architect/containers.json` (create new)
**Domain:** domain_2 (Design for New Solutions - 29%)
**Services:** EC2, ECS, EKS, Lambda, Batch
**Topics:**
- EC2 instance types, placement groups, Dedicated Hosts
- ECS task definitions, services, capacity providers
- ECS Fargate vs EC2 launch type
- EKS node groups, Fargate profiles, IRSA
- Lambda concurrency, layers, destinations, VPC access
- AWS Batch job queues, compute environments

---

### [x] SAP-3: Database Architecture (~28 questions)
**File:** `questions/architect/database_architecture.json` (create new)
**Domain:** domain_2 (Design for New Solutions - 29%)
**Services:** Aurora, DynamoDB, ElastiCache
**Topics:**
- Aurora Global Database, Serverless v2, cloning
- Aurora read replicas, failover, endpoints
- DynamoDB GSI/LSI design, capacity modes
- DynamoDB DAX, streams, global tables
- ElastiCache Redis vs Memcached
- ElastiCache cluster mode, replication

---

### [x] SAP-4: Application Integration (~28 questions)
**File:** `questions/architect/messaging_integration.json` (create new)
**Domain:** domain_2 (Design for New Solutions - 29%)
**Services:** SQS, SNS, EventBridge, Step Functions, API Gateway, AppSync
**Topics:**
- SQS Standard vs FIFO, dead letter queues, visibility timeout
- SNS topics, subscriptions, message filtering
- EventBridge rules, event buses, cross-account
- Step Functions Standard vs Express, state types
- API Gateway REST vs HTTP APIs, WebSocket
- AppSync GraphQL, resolvers, subscriptions

---

### [x] SAP-5: Migration Services (~28 questions)
**File:** `questions/architect/migration_services.json` (create new)
**Domain:** domain_4 (Accelerate Workload Migration - 20%)
**Services:** Migration Hub, Application Discovery, DMS, DataSync, Transfer Family, Snow Family
**Topics:**
- Migration Hub discovery and tracking
- Application Discovery agent vs agentless
- DMS homogeneous vs heterogeneous, CDC, validation
- DataSync agent deployment, task configuration
- Transfer Family SFTP/FTPS/FTP workflows
- Snowball vs Snowcone vs Snowmobile sizing

---

### [x] SAP-6: Cost Optimization (~22 questions)
**File:** `questions/architect/cost_strategies.json` (create new)
**Domain:** domain_3 (Continuous Improvement - 25%)
**Services:** Compute Optimizer, Spot Instances, Reserved Instances, Savings Plans, Cost Explorer, Budgets
**Topics:**
- Spot instance interruption handling, Spot Fleet
- RI Convertible vs Standard, payment options
- Savings Plans Compute vs EC2 Instance
- Cost Explorer analysis, forecasting, rightsizing
- Budgets alerts and automated actions
- Compute Optimizer recommendations

---

## SAA-C03: Solutions Architect Associate (33% coverage)

### [x] SAA-1: Security Fundamentals (~32 questions)
**File:** `questions/associate/security_fundamentals.json` (create new)
**Domain:** domain_1 (Design Secure Architectures - 30%)
**Services:** IAM, SCPs, KMS, Secrets Manager, ACM, WAF, Shield, Cognito
**Topics:**
- IAM policies evaluation logic
- IAM roles for services and cross-account
- Permission boundaries
- KMS key types, key policies, grants
- Secrets Manager rotation
- ACM certificate provisioning and renewal
- WAF rules and managed rule groups
- Shield Standard vs Advanced
- Cognito user pools vs identity pools

---

### [x] SAA-2: Resilient Architectures (~38 questions)
**File:** `questions/associate/resilience.json` (create new)
**Domain:** domain_2 (Design Resilient Architectures - 26%)
**Services:** EC2, Auto Scaling, ELB, Aurora, EBS, EFS, SQS, SNS, Backup
**Topics:**
- EC2 placement strategies, hibernation
- Auto Scaling policies, lifecycle hooks, termination policies
- ELB types comparison, health checks
- Aurora Multi-AZ, read replicas, failover
- EBS snapshots, encryption, volume types
- EFS performance modes, throughput modes
- SQS for decoupling, visibility timeout
- SNS fan-out patterns
- AWS Backup plans and vaults

---

### [x] SAA-3: High Performance (~28 questions)
**File:** `questions/associate/performance.json` (create new)
**Domain:** domain_3 (Design High-Performing Architectures - 24%)
**Services:** EC2 Instance Types, EBS Volume Types, S3 Storage Classes, ElastiCache, DAX, CloudFront, Kinesis
**Topics:**
- EC2 instance families and use cases
- EBS gp3/io2/st1/sc1 selection criteria
- S3 storage class transitions
- S3 Transfer Acceleration vs CloudFront
- ElastiCache for session management
- DAX for DynamoDB acceleration
- CloudFront caching behaviors
- Kinesis for real-time streaming

---

### [x] SAA-4: Cost Optimization (~22 questions)
**File:** `questions/associate/cost_management.json` (create new)
**Domain:** domain_4 (Design Cost-Optimized Architectures - 20%)
**Services:** Spot Instances, Reserved Instances, Savings Plans, S3 Lifecycle, Cost Explorer, Budgets
**Topics:**
- Spot instance use cases and limitations
- Reserved Instance types and flexibility
- Savings Plans coverage
- S3 Lifecycle rules and transitions
- S3 Intelligent-Tiering
- Cost Explorer reports
- Budget alerts

---

## SOA-C02: SysOps Administrator Associate (73% coverage)

### [x] SOA-1: Observability (~18 questions)
**File:** `questions/cloudops/observability.json` (create new)
**Domain:** domain_1 (Monitoring, Logging, and Remediation - 20%)
**Services:** X-Ray, CloudWatch Synthetics
**Topics:**
- X-Ray tracing concepts, sampling rules
- X-Ray groups and filter expressions
- X-Ray integration with Lambda, API Gateway
- CloudWatch Synthetics canary types
- Canary scripts and scheduling
- Synthetic monitoring vs real user monitoring

---

### [x] SOA-2: Reliability (~24 questions)
**File:** `questions/cloudops/reliability.json` (create new)
**Domain:** domain_2 (Reliability and Business Continuity - 16%)
**Services:** ELB Health Checks, Aurora, Snapshots
**Topics:**
- ELB health check types and thresholds
- Target group health check configuration
- Aurora cluster management
- Aurora cloning and backtrack
- EBS snapshot lifecycle
- RDS automated backups vs snapshots
- Cross-region snapshot copy

---

### [x] SOA-3: Deployment Automation (~28 questions)
**File:** `questions/cloudops/deployment.json` (create new)
**Domain:** domain_3 (Deployment, Provisioning, and Automation - 18%)
**Services:** OpsWorks, Elastic Beanstalk, CodePipeline, CodeDeploy
**Topics:**
- OpsWorks Stacks vs Chef Automate vs Puppet
- OpsWorks layers and lifecycle events
- Elastic Beanstalk deployment policies
- Elastic Beanstalk worker environments
- CodePipeline stages and actions
- CodePipeline manual approvals
- CodeDeploy deployment types (in-place, blue/green)
- CodeDeploy AppSpec hooks

---

### [x] SOA-4: Governance (~18 questions)
**File:** `questions/cloudops/governance.json` (create new)
**Domain:** domain_4 (Security and Compliance - 16%)
**Services:** Config Rules, Trusted Advisor
**Topics:**
- Config managed rules vs custom rules
- Config remediation actions
- Config aggregators for multi-account
- Conformance packs
- Trusted Advisor check categories
- Trusted Advisor vs Security Hub
- Trusted Advisor refresh and limits

---

### [x] SOA-5: Cost & Performance (~18 questions)
**File:** `questions/cloudops/cost_performance.json` (create new)
**Domain:** domain_6 (Cost and Performance Optimization - 12%)
**Services:** Cost Explorer, Budgets, EBS Optimization, Spot Instances
**Topics:**
- Cost Explorer analysis and reports
- Cost Explorer rightsizing recommendations
- Budget types and actions
- EBS IOPS and throughput optimization
- EC2 rightsizing strategies
- Spot instance management for SysOps

---

## DEA-C01: Data Engineer Associate (46% coverage)

### [x] DEA-1: Streaming & Ingestion (~45 questions)
**File:** `questions/data_engineer/streaming.json` (create new)
**Domain:** domain_1 (Data Ingestion and Transformation - 34%)
**Services:** Kinesis Data Streams, Kinesis Data Firehose, Kinesis Data Analytics, MSK, AppFlow, DMS
**Topics:**
- Kinesis Data Streams shards, scaling, consumers
- KCL vs Lambda consumers
- Enhanced fan-out
- Kinesis Data Firehose destinations
- Firehose transformations with Lambda
- Firehose buffering and compression
- Kinesis Data Analytics SQL vs Flink
- MSK cluster configuration
- MSK Connect
- AppFlow sources and destinations
- DMS task types and validation

---

### [x] DEA-2: ETL Processing (~40 questions)
**File:** `questions/data_engineer/etl_processing.json` (create new)
**Domain:** domain_1 (Data Ingestion and Transformation - 34%)
**Services:** Glue, Glue Crawlers, Glue ETL, Glue Data Catalog, EMR, Step Functions, Lambda
**Topics:**
- Glue job types (Spark, Python shell, Ray)
- Glue workflows and triggers
- Glue crawlers and classifiers
- Glue Data Catalog tables and partitions
- Glue schema registry
- EMR cluster types and applications
- EMR steps and EMRFS
- EMR on EKS
- Step Functions for ETL orchestration
- Lambda for lightweight transformations

---

### [x] DEA-3: Analytics Data Stores (~32 questions)
**File:** `questions/data_engineer/analytics_stores.json` (create new)
**Domain:** domain_2 (Data Store Management - 26%)
**Services:** Lake Formation, Redshift, Aurora, DocumentDB, OpenSearch
**Topics:**
- Lake Formation data lake setup
- Lake Formation permissions model
- Lake Formation governed tables
- Redshift clusters and node types
- Redshift Spectrum for S3 queries
- Redshift Serverless
- Redshift data sharing
- Aurora zero-ETL to Redshift
- DocumentDB compatibility and use cases
- OpenSearch domains and indexing
- OpenSearch Dashboards

---

### [x] DEA-4: Data Operations (~18 questions)
**File:** `questions/data_engineer/data_operations.json` (create new)
**Domain:** domain_3 (Data Operations and Support - 22%)
**Services:** MWAA, DataSync, Transfer Family
**Topics:**
- MWAA (Managed Airflow) environments
- MWAA DAGs and operators
- MWAA scaling and networking
- DataSync agent deployment
- DataSync task configuration and filtering
- DataSync scheduling and bandwidth
- Transfer Family protocols and workflows
- Transfer Family identity providers

---

### [x] DEA-5: Data Governance (~18 questions)
**File:** `questions/data_engineer/data_governance.json` (create new)
**Domain:** domain_4 (Data Security and Governance - 18%)
**Services:** Lake Formation Permissions, Glue Data Catalog Security
**Topics:**
- Lake Formation fine-grained access control
- Lake Formation row and column level security
- Lake Formation tag-based access control
- Glue Data Catalog resource policies
- Glue Data Catalog encryption
- Data lineage and cataloging best practices

---

## ANS-C01: Advanced Networking Specialty (88% coverage)

### [x] ANS-1: Load Balancing (~18 questions)
**File:** `questions/networking/load_balancing.json` (enhance existing)
**Domain:** domain_1 (Network Design - 30%)
**Services:** ALB, NLB
**Topics:**
- ALB vs NLB decision criteria
- ALB routing (path, host, header, query string)
- ALB authentication (Cognito, OIDC)
- NLB static IPs and PrivateLink
- NLB TCP/UDP/TLS listeners
- Cross-zone load balancing differences
- Health check configuration
- Sticky sessions comparison

---

### [x] ANS-2: IP Addressing (~10 questions)
**File:** `questions/networking/ip_addressing.json` (create new)
**Domain:** domain_1 (Network Design - 30%)
**Services:** CIDR, Elastic IP
**Topics:**
- CIDR notation and subnet calculations
- VPC CIDR restrictions (/16 to /28)
- Secondary CIDR blocks
- Elastic IP allocation and limits
- Elastic IP association patterns
- BYOIP (Bring Your Own IP)

---

### [x] ANS-3: Cloud WAN (~10 questions)
**File:** `questions/networking/cloud_wan.json` (create new)
**Domain:** domain_1 (Network Design - 30%)
**Services:** Cloud WAN
**Topics:**
- Cloud WAN vs Transit Gateway
- Core network and segments
- Attachments (VPC, VPN, Direct Connect)
- Network policies
- Global network management

---

### [x] ANS-4: Client VPN (~10 questions)
**File:** `questions/networking/client_vpn.json` (create new)
**Domain:** domain_2 (Network Implementation - 26%)
**Services:** Client VPN
**Topics:**
- Client VPN vs Site-to-Site VPN
- Authentication (AD, SAML, mutual TLS)
- Authorization rules
- Split-tunnel vs full-tunnel
- Connection logging

---

### [x] ANS-5: VPN CloudHub (~5 questions)
**File:** `questions/networking/site_to_site_vpn.json` (enhance existing)
**Domain:** domain_2 (Network Implementation - 26%)
**Services:** VPN CloudHub
**Topics:**
- VPN CloudHub architecture
- Hub-and-spoke VPN topology
- BGP routing with CloudHub

---

### [x] ANS-6: Resource Sharing (~8 questions)
**File:** `questions/networking/resource_sharing.json` (create new)
**Domain:** domain_2 (Network Implementation - 26%)
**Services:** AWS RAM, Hybrid DNS
**Topics:**
- AWS RAM shareable resources
- Sharing Transit Gateway across accounts
- Sharing Route 53 Resolver rules
- Hybrid DNS architecture patterns

---

### [x] ANS-7: Network Analysis (~6 questions)
**File:** `questions/networking/network_troubleshooting.json` (enhance existing)
**Domain:** domain_3 (Network Management and Operations - 20%)
**Services:** Network Access Analyzer
**Topics:**
- Network Access Analyzer vs Reachability Analyzer
- Access scopes and findings
- Identifying unintended network access

---

## SCS-C02: Security Specialty (80% coverage)

### [x] SCS-1: Identity & Federation (~18 questions)
**File:** `questions/security/identity_federation.json` (create new)
**Domain:** domain_4 (Identity and Access Management - 16%)
**Services:** SCPs, Directory Service, SSO, Resource Policies
**Topics:**
- SCP syntax and evaluation
- SCP inheritance in Organizations
- AWS Directory Service options
- Directory Service trust relationships
- IAM Identity Center (SSO)
- Permission sets
- Resource-based vs identity-based policies

---

### [x] SCS-2: Data Protection (~12 questions)
**File:** `questions/security/encryption.json` (create new)
**Domain:** domain_5 (Data Protection - 18%)
**Services:** Parameter Store, EBS Encryption
**Topics:**
- Parameter Store vs Secrets Manager
- Parameter Store tiers and policies
- EBS encryption defaults
- Encrypted AMI sharing
- Cross-account encrypted snapshots

---

### [x] SCS-3: Governance (~15 questions)
**File:** `questions/security/governance.json` (create new)
**Domain:** domain_6 (Management and Security Governance - 14%)
**Services:** Config Rules, Service Catalog, License Manager, Trusted Advisor
**Topics:**
- Config managed vs custom rules
- Config remediation
- Service Catalog portfolios
- License Manager configurations
- Trusted Advisor security checks

---

### [x] SCS-4: Lambda Security (~8 questions)
**File:** `questions/security/lambda_security.json` (create new)
**Domain:** domain_1 (Threat Detection and Incident Response - 14%)
**Services:** Lambda
**Topics:**
- Lambda execution role permissions
- Lambda resource-based policies
- Lambda VPC security
- Lambda environment encryption
- Lambda code signing

---

## Progress Summary

| Exam | Tasks | Completed |
|------|-------|-----------|
| SAP-C02 | 6 | 6 |
| SAA-C03 | 4 | 4 |
| SOA-C02 | 5 | 5 |
| DEA-C01 | 5 | 5 |
| ANS-C01 | 7 | 7 |
| SCS-C02 | 4 | 4 |
| **Total** | **31** | **31** |

---

*When completing a task, change `[ ]` to `[x]` and update the completed count above.*
