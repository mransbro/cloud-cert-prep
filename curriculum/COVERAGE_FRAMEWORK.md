# Exam Coverage Framework

A systematic approach to ensure we don't miss important topics for each AWS certification exam.

## 1. Source of Truth: Official Exam Guides

Each exam has an official exam guide from AWS. These define:
- **Domains** with percentage weights
- **Task statements** within each domain
- **In-scope AWS services**

### Exam Guide Links

| Exam | Code | Guide |
|------|------|-------|
| Advanced Networking | ANS-C01 | [Exam Guide](https://d1.awsstatic.com/training-and-certification/docs-advnetworking-spec/AWS-Certified-Advanced-Networking-Specialty_Exam-Guide.pdf) |
| Security Specialty | SCS-C02 | [Exam Guide](https://d1.awsstatic.com/training-and-certification/docs-security-spec/AWS-Certified-Security-Specialty_Exam-Guide.pdf) |
| Solutions Architect Pro | SAP-C02 | [Exam Guide](https://d1.awsstatic.com/training-and-certification/docs-sa-pro/AWS-Certified-Solutions-Architect-Professional_Exam-Guide.pdf) |
| Data Engineer | DEA-C01 | [Exam Guide](https://d1.awsstatic.com/training-and-certification/docs-data-engineer-associate/AWS-Certified-Data-Engineer-Associate_Exam-Guide.pdf) |
| SysOps Administrator | SOA-C02 | [Exam Guide](https://d1.awsstatic.com/training-and-certification/docs-sysops-associate/AWS-Certified-SysOps-Administrator-Associate_Exam-Guide.pdf) |
| Solutions Architect Assoc | SAA-C03 | [Exam Guide](https://d1.awsstatic.com/training-and-certification/docs-sa-assoc/AWS-Certified-Solutions-Architect-Associate_Exam-Guide.pdf) |

## 2. Coverage Checklist Process

### Step 1: Extract Task Statements

For each exam, extract all task statements from the exam guide. Example for ANS-C01:

```
Domain 1: Network Design (30%)
├── Task 1.1: Design edge networking services
│   ├── CloudFront distributions
│   ├── Global Accelerator
│   ├── Route 53 routing policies
│   └── ...
├── Task 1.2: Design DNS solutions
│   ├── Public/private hosted zones
│   ├── DNSSEC
│   ├── Route 53 Resolver
│   └── ...
```

### Step 2: Map Services to Tasks

Create a service → task mapping:

```yaml
VPC:
  - Network Design: CIDR planning, subnets, route tables
  - Network Implementation: VPC peering, endpoints
  - Network Security: Security groups, NACLs
  - Network Operations: Flow logs, troubleshooting

DHCP Option Sets:
  - Network Design: Custom DNS, domain names
  - Network Implementation: Hybrid DNS integration
```

### Step 3: Create Coverage Matrix

For each exam, maintain a coverage matrix:

| Service/Topic | Quick Q | Scenarios | Labs | Status |
|---------------|---------|-----------|------|--------|
| VPC basics | ✅ 12 | ✅ 5 | ✅ 2 | Complete |
| DHCP option sets | ✅ 7 | ✅ 1 | ❌ 0 | Need lab |
| Transit Gateway | ✅ 13 | ✅ 4 | ✅ 1 | Complete |
| IPv6 | ✅ 9 | ❌ 0 | ❌ 0 | Need scenarios |

### Step 4: Gap Analysis

Run coverage analysis script:

```bash
python scripts/coverage_analysis.py --exam ANS-C01
```

## 3. Service Coverage Checklist

### ANS-C01 In-Scope Services

Check each service has adequate coverage:

#### Networking Core
- [ ] VPC (subnets, route tables, CIDR)
- [x] DHCP option sets ← ADDED
- [ ] Elastic IP addresses
- [ ] ENI (Elastic Network Interface)
- [ ] Internet Gateway
- [ ] NAT Gateway/Instance
- [ ] VPC peering
- [ ] VPC endpoints (Gateway, Interface)

#### Hybrid Connectivity
- [ ] Direct Connect (connections, VIFs, LAGs)
- [ ] Direct Connect Gateway
- [ ] Site-to-Site VPN
- [ ] Client VPN
- [ ] Transit Gateway
- [ ] Cloud WAN

#### DNS
- [ ] Route 53 (hosted zones, routing policies)
- [ ] Route 53 Resolver (inbound/outbound endpoints)
- [ ] DNSSEC
- [ ] Route 53 ARC

#### Edge/CDN
- [ ] CloudFront
- [ ] Global Accelerator
- [ ] Lambda@Edge

#### Load Balancing
- [ ] ALB
- [ ] NLB
- [ ] Gateway Load Balancer
- [ ] Classic Load Balancer

#### Security
- [ ] Security Groups
- [ ] Network ACLs
- [ ] AWS Network Firewall
- [ ] AWS WAF
- [ ] AWS Shield

#### Monitoring
- [ ] VPC Flow Logs
- [ ] Traffic Mirroring
- [ ] Reachability Analyzer
- [ ] Network Access Analyzer

## 4. Automated Coverage Scripts

### Generate Coverage Report

```bash
# Generate coverage by exam
python scripts/coverage_analysis.py --exam ANS-C01

# Output:
# ANS-C01 Coverage Report
# =======================
# Domain 1: Network Design (30%)
#   - VPC: 12 quick, 5 scenarios ✅
#   - DHCP: 7 quick, 1 scenario ✅
#   - Transit Gateway: 13 quick, 4 scenarios ✅
#   - Missing: Cloud WAN, Client VPN ❌
```

### Find Missing Topics

```bash
# Compare against exam guide services
python scripts/find_gaps.py --exam ANS-C01 --exam-guide curriculum/ANS-C01/exam.json
```

## 5. Adding New Content Workflow

When adding questions for a topic:

1. **Check exam guide** - Which exams is this relevant for?
2. **Check existing coverage** - Do we already have questions?
3. **Add with proper tags** - Include all relevant exams and domains
4. **Update coverage matrix** - Mark topic as covered
5. **Create lab if applicable** - Hands-on reinforcement

### Question Quality Checklist

- [ ] Question tests understanding, not just recall
- [ ] Explanation provides learning value
- [ ] Tagged with correct exams and services
- [ ] Mapped to correct domain per exam
- [ ] Distractor options are plausible

## 6. Periodic Review Process

### Monthly

- [ ] Check AWS "What's New" for service updates
- [ ] Review any exam guide updates
- [ ] Add questions for new features

### Quarterly

- [ ] Run full coverage analysis for all exams
- [ ] Identify and fill gaps
- [ ] Review question quality (flag low-accuracy questions)
- [ ] Update labs for console/API changes

### Before Exam Updates

When AWS announces exam version changes:

- [ ] Download new exam guide
- [ ] Diff against current coverage
- [ ] Create plan for new topics
- [ ] Deprecate removed topics

## 7. Community Contributions

When accepting contributed questions:

1. Verify against exam guide relevance
2. Check for duplicates
3. Validate technical accuracy
4. Ensure proper tagging
5. Update coverage matrix

---

## Quick Reference: Missing Topic Detection

```bash
# List services mentioned in exam guide but missing questions
grep -r "services" curriculum/ANS-C01/exam.json | \
  while read service; do
    count=$(grep -r "$service" questions/ | wc -l)
    if [ $count -eq 0 ]; then
      echo "MISSING: $service"
    fi
  done
```
