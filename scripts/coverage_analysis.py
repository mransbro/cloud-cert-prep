#!/usr/bin/env python3
"""Analyze question coverage for AWS certification exams."""

import json
import argparse
from pathlib import Path
from collections import defaultdict

# In-scope services per exam (from official exam guides)
EXAM_SERVICES = {
    "ANS-C01": {
        "domain_1": {
            "name": "Network Design (30%)",
            "services": [
                "VPC", "Subnets", "Route Tables", "CIDR",
                "DHCP Option Sets", "Elastic IP", "ENI",
                "Internet Gateway", "NAT Gateway",
                "VPC Peering", "VPC Endpoints", "PrivateLink",
                "Transit Gateway", "Cloud WAN",
                "Route 53", "Route 53 Resolver", "DNSSEC",
                "CloudFront", "Global Accelerator",
                "ALB", "NLB", "Gateway Load Balancer",
            ]
        },
        "domain_2": {
            "name": "Network Implementation (26%)",
            "services": [
                "Direct Connect", "Direct Connect Gateway",
                "Site-to-Site VPN", "Client VPN",
                "Transit Gateway", "VPN CloudHub",
                "Route 53 Resolver", "Hybrid DNS",
                "AWS RAM", "VPC Sharing",
            ]
        },
        "domain_3": {
            "name": "Network Management and Operations (20%)",
            "services": [
                "VPC Flow Logs", "Traffic Mirroring",
                "Reachability Analyzer", "Network Access Analyzer",
                "CloudWatch", "CloudWatch Logs",
                "Transit Gateway Network Manager",
            ]
        },
        "domain_4": {
            "name": "Network Security (24%)",
            "services": [
                "Security Groups", "NACLs",
                "Network Firewall", "WAF", "Shield",
                "Firewall Manager",
                "Gateway Load Balancer",
                "VPC Endpoints", "PrivateLink",
            ]
        }
    },
    "SCS-C02": {
        "domain_1": {
            "name": "Threat Detection and Incident Response (14%)",
            "services": [
                "GuardDuty", "Security Hub", "Detective",
                "CloudTrail", "CloudWatch",
                "EventBridge", "Lambda",
            ]
        },
        "domain_2": {
            "name": "Security Logging and Monitoring (18%)",
            "services": [
                "CloudTrail", "CloudWatch Logs",
                "VPC Flow Logs", "S3 Access Logs",
                "Config", "Security Hub",
            ]
        },
        "domain_3": {
            "name": "Infrastructure Security (20%)",
            "services": [
                "VPC", "Security Groups", "NACLs",
                "Network Firewall", "WAF", "Shield",
                "Systems Manager", "Inspector",
            ]
        },
        "domain_4": {
            "name": "Identity and Access Management (16%)",
            "services": [
                "IAM", "IAM Access Analyzer",
                "Organizations", "SCPs",
                "Cognito", "Directory Service",
                "SSO", "Resource Policies",
            ]
        },
        "domain_5": {
            "name": "Data Protection (18%)",
            "services": [
                "KMS", "CloudHSM",
                "Secrets Manager", "Parameter Store",
                "ACM", "Macie",
                "S3 Encryption", "EBS Encryption",
            ]
        },
        "domain_6": {
            "name": "Management and Security Governance (14%)",
            "services": [
                "Organizations", "Control Tower",
                "Config Rules", "Service Catalog",
                "License Manager", "Trusted Advisor",
            ]
        }
    },
    "SAP-C02": {
        "domain_1": {
            "name": "Design for Organizational Complexity (26%)",
            "services": [
                "Organizations", "Control Tower", "SCPs",
                "AWS RAM", "Service Catalog",
                "Multi-Account Strategy", "Landing Zone",
                "Cross-Account Access", "Tagging Strategies",
            ]
        },
        "domain_2": {
            "name": "Design for New Solutions (29%)",
            "services": [
                "VPC", "Transit Gateway", "Direct Connect",
                "Route 53", "CloudFront", "Global Accelerator",
                "EC2", "ECS", "EKS", "Lambda",
                "RDS", "Aurora", "DynamoDB", "ElastiCache",
                "S3", "EBS", "EFS", "FSx",
                "SQS", "SNS", "EventBridge", "Step Functions",
                "API Gateway", "AppSync",
            ]
        },
        "domain_3": {
            "name": "Continuous Improvement (25%)",
            "services": [
                "Cost Explorer", "Budgets", "Cost Allocation Tags",
                "Trusted Advisor", "Compute Optimizer",
                "CloudWatch", "X-Ray", "CloudTrail",
                "Well-Architected Tool",
                "Auto Scaling", "Spot Instances", "Savings Plans",
            ]
        },
        "domain_4": {
            "name": "Accelerate Workload Migration (20%)",
            "services": [
                "Migration Hub", "Application Discovery",
                "Server Migration Service", "DMS",
                "DataSync", "Transfer Family",
                "Snowball", "Snowcone", "Snowmobile",
                "VM Import/Export",
            ]
        }
    },
    "SAA-C03": {
        "domain_1": {
            "name": "Design Secure Architectures (30%)",
            "services": [
                "IAM", "IAM Policies", "IAM Roles",
                "Organizations", "SCPs",
                "VPC", "Security Groups", "NACLs",
                "KMS", "Secrets Manager", "ACM",
                "WAF", "Shield", "Cognito",
            ]
        },
        "domain_2": {
            "name": "Design Resilient Architectures (26%)",
            "services": [
                "EC2", "Auto Scaling", "ELB",
                "RDS", "Aurora", "DynamoDB",
                "S3", "EBS", "EFS",
                "Route 53", "CloudFront",
                "SQS", "SNS",
                "Backup", "Disaster Recovery",
            ]
        },
        "domain_3": {
            "name": "Design High-Performing Architectures (24%)",
            "services": [
                "EC2 Instance Types", "EBS Volume Types",
                "S3 Storage Classes", "S3 Transfer Acceleration",
                "ElastiCache", "DAX",
                "CloudFront", "Global Accelerator",
                "Kinesis", "Lambda",
            ]
        },
        "domain_4": {
            "name": "Design Cost-Optimized Architectures (20%)",
            "services": [
                "Spot Instances", "Reserved Instances", "Savings Plans",
                "S3 Lifecycle", "S3 Intelligent-Tiering",
                "Cost Explorer", "Budgets",
                "Compute Optimizer", "Trusted Advisor",
                "Right-sizing",
            ]
        }
    },
    "SOA-C02": {
        "domain_1": {
            "name": "Monitoring, Logging, and Remediation (20%)",
            "services": [
                "CloudWatch Metrics", "CloudWatch Alarms",
                "CloudWatch Logs", "CloudWatch Logs Insights",
                "CloudWatch Dashboards", "CloudWatch Synthetics",
                "EventBridge", "X-Ray",
                "CloudTrail",
            ]
        },
        "domain_2": {
            "name": "Reliability and Business Continuity (16%)",
            "services": [
                "Auto Scaling", "ELB Health Checks",
                "RDS Multi-AZ", "Aurora",
                "Backup", "Snapshots",
                "Route 53 Health Checks",
                "Disaster Recovery",
            ]
        },
        "domain_3": {
            "name": "Deployment, Provisioning, and Automation (18%)",
            "services": [
                "CloudFormation", "CloudFormation StackSets",
                "Systems Manager", "SSM Automation",
                "SSM State Manager", "SSM Patch Manager",
                "OpsWorks", "Elastic Beanstalk",
                "CodePipeline", "CodeDeploy",
            ]
        },
        "domain_4": {
            "name": "Security and Compliance (16%)",
            "services": [
                "IAM", "IAM Policies",
                "Config", "Config Rules",
                "Inspector", "GuardDuty",
                "Security Hub", "Trusted Advisor",
                "Secrets Manager", "KMS",
            ]
        },
        "domain_5": {
            "name": "Networking and Content Delivery (18%)",
            "services": [
                "VPC", "Subnets", "Route Tables",
                "Security Groups", "NACLs",
                "NAT Gateway", "Internet Gateway",
                "VPC Peering", "Transit Gateway",
                "CloudFront", "Route 53",
            ]
        },
        "domain_6": {
            "name": "Cost and Performance Optimization (12%)",
            "services": [
                "Cost Explorer", "Budgets",
                "Compute Optimizer", "Trusted Advisor",
                "S3 Storage Classes", "EBS Optimization",
                "Right-sizing", "Spot Instances",
            ]
        }
    },
    "DEA-C01": {
        "domain_1": {
            "name": "Data Ingestion and Transformation (34%)",
            "services": [
                "Kinesis Data Streams", "Kinesis Data Firehose",
                "Kinesis Data Analytics", "MSK",
                "Glue", "Glue Crawlers", "Glue ETL",
                "EMR", "Step Functions",
                "Lambda", "EventBridge",
                "AppFlow", "DMS",
            ]
        },
        "domain_2": {
            "name": "Data Store Management (26%)",
            "services": [
                "S3", "S3 Lifecycle", "S3 Storage Classes",
                "Lake Formation", "Glue Data Catalog",
                "RDS", "Aurora", "Redshift",
                "DynamoDB", "DocumentDB",
                "ElastiCache", "OpenSearch",
            ]
        },
        "domain_3": {
            "name": "Data Operations and Support (22%)",
            "services": [
                "CloudWatch", "CloudWatch Logs",
                "CloudTrail", "EventBridge",
                "Step Functions", "MWAA",
                "DataSync", "Transfer Family",
                "Backup",
            ]
        },
        "domain_4": {
            "name": "Data Security and Governance (18%)",
            "services": [
                "Lake Formation Permissions",
                "Glue Data Catalog Security",
                "KMS", "Secrets Manager",
                "IAM", "VPC Endpoints",
                "Macie", "CloudTrail",
            ]
        }
    }
}


def load_all_questions(questions_dir: Path) -> dict:
    """Load all questions and index by service."""
    service_questions = defaultdict(lambda: {"quick": 0, "scenario": 0, "files": set()})
    
    for json_file in questions_dir.rglob("*.json"):
        try:
            with open(json_file) as f:
                data = json.load(f)
        except json.JSONDecodeError:
            continue
        
        for q in data.get("questions", []):
            tags = q.get("tags", {})
            services = tags.get("services", [])
            q_type = q.get("type", "quick")
            
            for service in services:
                service_questions[service][q_type] += 1
                service_questions[service]["files"].add(str(json_file.name))
    
    return service_questions


def analyze_exam_coverage(exam_code: str, service_questions: dict) -> dict:
    """Analyze coverage for a specific exam."""
    if exam_code not in EXAM_SERVICES:
        return {"error": f"Unknown exam: {exam_code}"}
    
    exam_domains = EXAM_SERVICES[exam_code]
    report = {
        "exam": exam_code,
        "domains": {},
        "missing": [],
        "covered": [],
        "stats": {"total_services": 0, "covered_services": 0}
    }
    
    all_services = set()
    
    for domain_id, domain_info in exam_domains.items():
        domain_report = {
            "name": domain_info["name"],
            "services": {}
        }
        
        for service in domain_info["services"]:
            all_services.add(service)
            
            # Check for exact match or partial match
            found = False
            for indexed_service in service_questions:
                if service.lower() in indexed_service.lower() or indexed_service.lower() in service.lower():
                    sq = service_questions[indexed_service]
                    domain_report["services"][service] = {
                        "quick": sq["quick"],
                        "scenario": sq["scenario"],
                        "status": "✅" if sq["quick"] > 0 else "⚠️"
                    }
                    found = True
                    break
            
            if not found:
                domain_report["services"][service] = {
                    "quick": 0,
                    "scenario": 0,
                    "status": "❌"
                }
                report["missing"].append(f"{domain_id}: {service}")
            else:
                report["covered"].append(service)
        
        report["domains"][domain_id] = domain_report
    
    report["stats"]["total_services"] = len(all_services)
    report["stats"]["covered_services"] = len(report["covered"])
    
    return report


def print_report(report: dict):
    """Print coverage report."""
    if "error" in report:
        print(f"Error: {report['error']}")
        return
    
    print(f"\n{'='*60}")
    print(f" {report['exam']} Coverage Report")
    print(f"{'='*60}\n")
    
    stats = report["stats"]
    coverage_pct = (stats["covered_services"] / stats["total_services"] * 100) if stats["total_services"] > 0 else 0
    print(f"Overall Coverage: {stats['covered_services']}/{stats['total_services']} services ({coverage_pct:.0f}%)\n")
    
    for domain_id, domain in report["domains"].items():
        print(f"\n{domain['name']}")
        print("-" * 50)
        
        for service, data in domain["services"].items():
            status = data["status"]
            quick = data["quick"]
            scenario = data["scenario"]
            print(f"  {status} {service}: {quick} quick, {scenario} scenarios")
    
    if report["missing"]:
        print(f"\n{'='*60}")
        print(" MISSING TOPICS (Need Questions)")
        print(f"{'='*60}")
        for item in report["missing"]:
            print(f"  ❌ {item}")
    
    print()


def main():
    parser = argparse.ArgumentParser(description="Analyze exam question coverage")
    parser.add_argument("--exam", default="ANS-C01", help="Exam code (ANS-C01, SCS-C02, etc.)")
    parser.add_argument("--all", action="store_true", help="Analyze all exams")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    questions_dir = Path(__file__).parent.parent / "questions"
    curriculum_dir = Path(__file__).parent.parent / "curriculum"
    
    # Load all questions
    service_questions = load_all_questions(questions_dir)
    
    # Also load curriculum questions
    for content_file in curriculum_dir.rglob("content.json"):
        try:
            with open(content_file) as f:
                data = json.load(f)
            for q in data.get("questions", []):
                tags = q.get("tags", {})
                services = tags.get("services", [])
                q_type = q.get("type", "quick")
                for service in services:
                    service_questions[service][q_type] += 1
        except json.JSONDecodeError:
            continue
    
    if args.all:
        exams = list(EXAM_SERVICES.keys())
    else:
        exams = [args.exam]
    
    for exam in exams:
        report = analyze_exam_coverage(exam, service_questions)
        
        if args.json:
            # Convert sets to lists for JSON serialization
            print(json.dumps(report, indent=2, default=list))
        else:
            print_report(report)


if __name__ == "__main__":
    main()
