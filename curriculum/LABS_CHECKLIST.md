# Labs Checklist

Pick any unchecked task, complete it, then mark it `[x]`.

See `curriculum/AGENT_PROMPT.md` for lab JSON format.

---

## SAP-C02: Solutions Architect Professional

### [ ] SAP-LAB-1: Multi-Account Setup (~4 labs)
**File:** `curriculum/SAP-C02/domain_1/labs.json` (create)
**Topics:**
- Set up AWS Organizations with OUs
- Create and test Service Control Policies
- Configure cross-account IAM roles
- Implement tagging strategy with Tag Policies

---

### [ ] SAP-LAB-2: Container Deployment (~4 labs)
**File:** `curriculum/SAP-C02/domain_2/labs.json` (create)
**Topics:**
- Deploy ECS service with Fargate
- Set up EKS cluster with managed node groups
- Configure Lambda with container images
- Implement blue/green deployment with CodeDeploy

---

### [ ] SAP-LAB-3: Database Migration (~3 labs)
**File:** `curriculum/SAP-C02/domain_4/labs.json` (create)
**Topics:**
- Migrate MySQL to Aurora using DMS
- Set up Aurora Global Database
- Configure DynamoDB global tables

---

### [ ] SAP-LAB-4: Hybrid Architecture (~3 labs)
**File:** `curriculum/SAP-C02/domain_2/labs.json` (enhance)
**Topics:**
- Simulate Site-to-Site VPN with two VPCs
- Configure Transit Gateway with multiple VPCs
- Set up Route 53 Resolver for hybrid DNS

---

## SAA-C03: Solutions Architect Associate

### [ ] SAA-LAB-1: High Availability (~4 labs)
**File:** `curriculum/SAA-C03/domain_2/labs.json` (create)
**Topics:**
- Deploy multi-AZ web application with ALB
- Configure Auto Scaling with custom metrics
- Set up RDS Multi-AZ with failover testing
- Implement S3 cross-region replication

---

### [ ] SAA-LAB-2: Serverless Application (~3 labs)
**File:** `curriculum/SAA-C03/domain_2/labs.json` (enhance)
**Topics:**
- Build API with Lambda and API Gateway
- Implement SQS-triggered Lambda processing
- Create Step Functions workflow for order processing

---

### [ ] SAA-LAB-3: Security Implementation (~3 labs)
**File:** `curriculum/SAA-C03/domain_1/labs.json` (create)
**Topics:**
- Configure KMS with key rotation
- Implement Secrets Manager with RDS
- Set up WAF rules for CloudFront

---

## SOA-C02: SysOps Administrator Associate

### [ ] SOA-LAB-1: Monitoring Setup (~4 labs)
**File:** `curriculum/SOA-C02/domain_1/labs.json` (create)
**Topics:**
- Create CloudWatch dashboard with custom metrics
- Configure CloudWatch alarms with SNS notifications
- Set up CloudWatch Logs Insights queries
- Implement X-Ray tracing for Lambda

---

### [ ] SOA-LAB-2: Automation (~4 labs)
**File:** `curriculum/SOA-C02/domain_3/labs.json` (create)
**Topics:**
- Deploy infrastructure with CloudFormation
- Configure Systems Manager Patch Manager
- Create SSM Automation runbook
- Set up CodePipeline for infrastructure deployment

---

### [ ] SOA-LAB-3: Backup & Recovery (~3 labs)
**File:** `curriculum/SOA-C02/domain_2/labs.json` (create)
**Topics:**
- Configure AWS Backup with cross-region copy
- Test RDS point-in-time recovery
- Implement EBS snapshot lifecycle with DLM

---

## DEA-C01: Data Engineer Associate

### [ ] DEA-LAB-1: Streaming Pipeline (~4 labs)
**File:** `curriculum/DEA-C01/domain_1/labs.json` (create)
**Topics:**
- Build Kinesis Data Streams producer/consumer
- Configure Kinesis Firehose to S3 with transformation
- Set up Kinesis Data Analytics SQL application
- Implement MSK cluster with producers

---

### [ ] DEA-LAB-2: ETL Pipeline (~4 labs)
**File:** `curriculum/DEA-C01/domain_1/labs.json` (enhance)
**Topics:**
- Create Glue crawler and data catalog
- Build Glue ETL job with PySpark
- Orchestrate ETL with Step Functions
- Set up EMR cluster with Spark job

---

### [ ] DEA-LAB-3: Data Lake (~3 labs)
**File:** `curriculum/DEA-C01/domain_2/labs.json` (create)
**Topics:**
- Configure Lake Formation with S3 data lake
- Set up Lake Formation permissions
- Query data lake with Athena and Redshift Spectrum

---

### [ ] DEA-LAB-4: Data Warehousing (~3 labs)
**File:** `curriculum/DEA-C01/domain_2/labs.json` (enhance)
**Topics:**
- Deploy Redshift Serverless
- Configure Redshift data sharing
- Set up Aurora zero-ETL to Redshift

---

## ANS-C01: Advanced Networking Specialty

### [ ] ANS-LAB-1: VPC Design (~4 labs)
**File:** `curriculum/ANS-C01/domain_1_network_design/labs.json` (enhance)
**Topics:**
- Build multi-tier VPC with public/private subnets
- Configure VPC endpoints (Gateway and Interface)
- Set up VPC peering with route tables
- Implement Transit Gateway with multiple VPCs

---

### [ ] ANS-LAB-2: Hybrid Connectivity (~4 labs)
**File:** `curriculum/ANS-C01/domain_2_network_implementation/labs.json` (enhance)
**Topics:**
- Simulate Direct Connect with VPN
- Configure Site-to-Site VPN with BGP
- Set up Client VPN with certificate authentication
- Implement hybrid DNS with Route 53 Resolver

---

### [ ] ANS-LAB-3: Network Security (~3 labs)
**File:** `curriculum/ANS-C01/domain_4_network_security/labs.json` (enhance)
**Topics:**
- Deploy AWS Network Firewall with rules
- Configure Gateway Load Balancer with appliance
- Set up VPC Traffic Mirroring

---

### [ ] ANS-LAB-4: Network Troubleshooting (~3 labs)
**File:** `curriculum/ANS-C01/domain_3_network_operations/labs.json` (enhance)
**Topics:**
- Analyze VPC Flow Logs with CloudWatch Insights
- Use Reachability Analyzer for connectivity issues
- Troubleshoot with Network Access Analyzer

---

## SCS-C02: Security Specialty

### [ ] SCS-LAB-1: Threat Detection (~4 labs)
**File:** `curriculum/SCS-C02/domain_1/labs.json` (create)
**Topics:**
- Enable and configure GuardDuty
- Set up Security Hub with standards
- Configure Detective for investigation
- Create EventBridge rules for security automation

---

### [ ] SCS-LAB-2: Identity Security (~3 labs)
**File:** `curriculum/SCS-C02/domain_4/labs.json` (create)
**Topics:**
- Configure IAM Identity Center (SSO)
- Set up AWS Directory Service
- Implement permission boundaries

---

### [ ] SCS-LAB-3: Data Protection (~3 labs)
**File:** `curriculum/SCS-C02/domain_5/labs.json` (create)
**Topics:**
- Configure KMS with cross-account access
- Set up Macie for S3 data discovery
- Implement Secrets Manager rotation for RDS

---

### [ ] SCS-LAB-4: Compliance Automation (~3 labs)
**File:** `curriculum/SCS-C02/domain_6/labs.json` (create)
**Topics:**
- Deploy Config rules with remediation
- Set up conformance packs
- Configure Service Catalog portfolio

---

## Progress Summary

| Exam | Lab Tasks | Completed |
|------|-----------|-----------|
| SAP-C02 | 4 | 0 |
| SAA-C03 | 3 | 0 |
| SOA-C02 | 3 | 0 |
| DEA-C01 | 4 | 0 |
| ANS-C01 | 4 | 0 |
| SCS-C02 | 4 | 0 |
| **Total** | **22** | **0** |

---

*When completing a task, change `[ ]` to `[x]` and update the completed count above.*
