#!/usr/bin/env python3
"""Script to add tags to question files based on service and exam mappings."""

import json
from pathlib import Path

# Map services to relevant exams
SERVICE_TO_EXAMS = {
    # Networking services -> ANS-C01 primary
    "vpc": ["ANS-C01", "SAP-C02", "SAA-C03"],
    "transitgateway": ["ANS-C01", "SAP-C02"],
    "directconnect": ["ANS-C01", "SAP-C02"],
    "site_to_site_vpn": ["ANS-C01", "SAP-C02"],
    "route53": ["ANS-C01", "SAP-C02", "SAA-C03"],
    "route53_arc": ["ANS-C01", "SAP-C02"],
    "cloudfront": ["ANS-C01", "SAP-C02", "SAA-C03"],
    "global_accelerator": ["ANS-C01", "SAP-C02"],
    "load_balancing": ["ANS-C01", "SAP-C02", "SAA-C03"],
    "privatelink": ["ANS-C01", "SAP-C02", "SCS-C02"],
    "network_firewall": ["ANS-C01", "SCS-C02"],
    "gateway_load_balancer": ["ANS-C01", "SCS-C02"],
    "flow_logs": ["ANS-C01", "SCS-C02"],
    "traffic_mirroring": ["ANS-C01", "SCS-C02"],
    "network_troubleshooting": ["ANS-C01"],
    "network_performance": ["ANS-C01"],
    "hybrid_connectivity": ["ANS-C01", "SAP-C02"],
    "dnssec": ["ANS-C01", "SCS-C02"],
    "ipv6": ["ANS-C01"],
    "vpc_lattice": ["ANS-C01", "SAP-C02"],
    
    # Security services -> SCS-C02 primary
    "iam": ["SCS-C02", "SAP-C02", "SAA-C03"],
    "iam_access_analyzer": ["SCS-C02", "SAP-C02"],
    "kms": ["SCS-C02", "SAP-C02", "DEA-C01"],
    "secrets_manager": ["SCS-C02", "SAP-C02"],
    "cloudtrail": ["SCS-C02", "SAP-C02"],
    "guardduty": ["SCS-C02"],
    "security_hub": ["SCS-C02"],
    "inspector": ["SCS-C02"],
    "macie": ["SCS-C02", "DEA-C01"],
    "detective": ["SCS-C02"],
    "config_rules": ["SCS-C02", "SOA-C02"],
    "waf_logging": ["SCS-C02", "ANS-C01"],
    "shield": ["SCS-C02", "ANS-C01"],
    "firewall_manager": ["SCS-C02", "ANS-C01"],
    "cognito": ["SCS-C02", "SAP-C02"],
    "acm_private_ca": ["SCS-C02"],
    "cloudhsm": ["SCS-C02"],
    "organizations": ["SCS-C02", "SAP-C02"],
    "control_tower": ["SCS-C02", "SAP-C02"],
    "audit_compliance": ["SCS-C02"],
    "incident_response": ["SCS-C02"],
    "data_protection": ["SCS-C02", "DEA-C01"],
    "policy_models": ["SCS-C02"],
    "verified_access": ["SCS-C02", "ANS-C01"],
    "verified_permissions": ["SCS-C02"],
    "security_lake": ["SCS-C02"],
    "systems_manager_security": ["SCS-C02", "SOA-C02"],
    
    # Architect services -> SAP-C02 primary
    "disaster_recovery": ["SAP-C02"],
    "migration_strategies": ["SAP-C02"],
    "migration_assessment": ["SAP-C02"],
    "multi_account_strategy": ["SAP-C02", "SCS-C02"],
    "cost_optimization": ["SAP-C02", "SAA-C03", "SOA-C02"],
    "performance_optimization": ["SAP-C02"],
    "operational_excellence": ["SAP-C02", "SOA-C02"],
    "serverless_patterns": ["SAP-C02", "SAA-C03"],
    "deployment_strategies": ["SAP-C02", "SOA-C02"],
    "storage": ["SAP-C02", "SAA-C03"],
    "compute": ["SAP-C02", "SAA-C03"],
    "application_integration": ["SAP-C02", "SAA-C03"],
    "data_lake_architecture": ["SAP-C02", "DEA-C01"],
    "tagging_cost_visibility": ["SAP-C02", "SOA-C02"],
    
    # Data Engineer services -> DEA-C01 primary
    "data_stores": ["DEA-C01", "SAP-C02"],
    "ingestion_transformation": ["DEA-C01"],
    "operations_support": ["DEA-C01", "SOA-C02"],
    "security_governance": ["DEA-C01", "SCS-C02"],
    
    # CloudOps services -> SOA-C02 primary
    "cloudwatch": ["SOA-C02", "SAP-C02"],
    "cloudformation": ["SOA-C02", "SAP-C02"],
    "systems_manager": ["SOA-C02", "SCS-C02"],
    "auto_scaling": ["SOA-C02", "SAP-C02", "SAA-C03"],
    "elasticache": ["SOA-C02", "SAP-C02"],
    "eventbridge": ["SOA-C02", "SAP-C02"],
    "aws_backup": ["SOA-C02", "SAP-C02"],
    "troubleshooting": ["SOA-C02"],
    
    # Associate services -> SAA-C03 primary
    "compute_solutions": ["SAA-C03"],
    "storage_solutions": ["SAA-C03", "SAP-C02"],
    "database_solutions": ["SAA-C03", "SAP-C02"],
    "network_architectures": ["SAA-C03", "ANS-C01"],
    "high_availability": ["SAA-C03", "SAP-C02"],
    "scalable_architectures": ["SAA-C03", "SAP-C02"],
    "secure_access": ["SAA-C03", "SCS-C02"],
    "secure_workloads": ["SAA-C03", "SCS-C02"],
    "data_ingestion": ["SAA-C03", "DEA-C01"],
    "data_security": ["SAA-C03", "SCS-C02", "DEA-C01"],
    
    # General data services
    "s3": ["SAA-C03", "SAP-C02", "DEA-C01", "SCS-C02"],
    "dynamodb": ["SAA-C03", "SAP-C02", "DEA-C01"],
    "rds": ["SAA-C03", "SAP-C02", "DEA-C01"],
}

# Map folder to primary exam
FOLDER_TO_EXAM = {
    "networking": "ANS-C01",
    "security": "SCS-C02",
    "architect": "SAP-C02",
    "data_engineer": "DEA-C01",
    "cloudops": "SOA-C02",
    "associate": "SAA-C03",
    "data": "SAA-C03",  # General data services
}

# Map folder to domain mapping
FOLDER_TO_DOMAINS = {
    "networking": {
        "ANS-C01": {
            "default": "domain_1",
            "security": "domain_4",
            "operations": "domain_3",
        }
    },
    "security": {
        "SCS-C02": {
            "default": "domain_1",
        }
    },
}


def get_service_name(filename: str) -> str:
    """Extract service name from filename."""
    return filename.replace(".json", "")


def get_exams_for_service(service: str, folder: str) -> list[str]:
    """Get list of exams this service is relevant to."""
    if service in SERVICE_TO_EXAMS:
        return SERVICE_TO_EXAMS[service]
    # Default to folder's primary exam
    primary = FOLDER_TO_EXAM.get(folder, "SAA-C03")
    return [primary]


def get_service_display_name(service: str) -> str:
    """Convert filename to display service name."""
    # Map of special cases
    display_names = {
        "vpc": "VPC",
        "transitgateway": "Transit Gateway",
        "directconnect": "Direct Connect",
        "site_to_site_vpn": "Site-to-Site VPN",
        "route53": "Route 53",
        "route53_arc": "Route 53 ARC",
        "cloudfront": "CloudFront",
        "global_accelerator": "Global Accelerator",
        "load_balancing": "Elastic Load Balancing",
        "privatelink": "PrivateLink",
        "network_firewall": "Network Firewall",
        "gateway_load_balancer": "Gateway Load Balancer",
        "flow_logs": "VPC Flow Logs",
        "traffic_mirroring": "Traffic Mirroring",
        "dnssec": "DNSSEC",
        "ipv6": "IPv6",
        "vpc_lattice": "VPC Lattice",
        "iam": "IAM",
        "iam_access_analyzer": "IAM Access Analyzer",
        "kms": "KMS",
        "secrets_manager": "Secrets Manager",
        "cloudtrail": "CloudTrail",
        "guardduty": "GuardDuty",
        "security_hub": "Security Hub",
        "inspector": "Inspector",
        "macie": "Macie",
        "detective": "Detective",
        "config_rules": "AWS Config",
        "waf_logging": "WAF",
        "shield": "Shield",
        "firewall_manager": "Firewall Manager",
        "cognito": "Cognito",
        "acm_private_ca": "ACM Private CA",
        "cloudhsm": "CloudHSM",
        "organizations": "Organizations",
        "control_tower": "Control Tower",
        "verified_access": "Verified Access",
        "verified_permissions": "Verified Permissions",
        "security_lake": "Security Lake",
        "systems_manager_security": "Systems Manager",
        "cloudwatch": "CloudWatch",
        "cloudformation": "CloudFormation",
        "systems_manager": "Systems Manager",
        "auto_scaling": "Auto Scaling",
        "elasticache": "ElastiCache",
        "eventbridge": "EventBridge",
        "aws_backup": "AWS Backup",
        "s3": "S3",
        "dynamodb": "DynamoDB",
        "rds": "RDS",
    }
    return display_names.get(service, service.replace("_", " ").title())


def tag_question_file(filepath: Path) -> bool:
    """Add tags to a question file. Returns True if modified."""
    folder = filepath.parent.name
    service = get_service_name(filepath.name)
    
    with open(filepath, "r") as f:
        data = json.load(f)
    
    # Skip if already has per-question tags
    questions = data.get("questions", [])
    if questions and "tags" in questions[0]:
        print(f"  Skipping {filepath.name} (already tagged)")
        return False
    
    exams = get_exams_for_service(service, folder)
    service_display = get_service_display_name(service)
    primary_exam = FOLDER_TO_EXAM.get(folder, "SAA-C03")
    
    # Add file-level services field
    data["services"] = [service_display]
    
    # Add tags to each question
    for q in questions:
        q["tags"] = {
            "exams": exams,
            "services": [service_display],
            "domains": {primary_exam: "domain_1"}
        }
    
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)
    
    print(f"  Tagged {filepath.name}: {len(questions)} questions -> {exams}")
    return True


def main():
    questions_dir = Path(__file__).parent.parent / "questions"
    
    modified_count = 0
    for folder in questions_dir.iterdir():
        if folder.is_dir():
            print(f"\n{folder.name}/")
            for json_file in sorted(folder.glob("*.json")):
                if tag_question_file(json_file):
                    modified_count += 1
    
    print(f"\n✓ Tagged {modified_count} files")


if __name__ == "__main__":
    main()
