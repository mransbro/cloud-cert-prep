#!/usr/bin/env python3
"""Script to add tags to curriculum content.json files."""

import json
from pathlib import Path

# Service display names
SERVICE_NAMES = {
    "cloudfront": "CloudFront",
    "global_accelerator": "Global Accelerator",
    "route53": "Route 53",
    "route53_arc": "Route 53 ARC",
    "load_balancing": "Elastic Load Balancing",
    "vpc": "VPC",
    "transitgateway": "Transit Gateway",
    "hybrid_connectivity": "Hybrid Connectivity",
    "directconnect": "Direct Connect",
    "site_to_site_vpn": "Site-to-Site VPN",
    "privatelink": "PrivateLink",
    "flow_logs": "VPC Flow Logs",
    "traffic_mirroring": "Traffic Mirroring",
    "network_troubleshooting": "Network Troubleshooting",
    "network_performance": "Network Performance",
    "network_firewall": "Network Firewall",
    "gateway_load_balancer": "Gateway Load Balancer",
    "dnssec": "DNSSEC",
}


def infer_services_from_question(question: dict) -> list[str]:
    """Infer services from question text."""
    text = question.get("question", "") + question.get("explanation", "")
    text += question.get("situation", "") + question.get("solution", "")
    text = text.lower()
    
    services = []
    service_keywords = {
        "VPC": ["vpc", "subnet", "cidr", "route table"],
        "Transit Gateway": ["transit gateway", "tgw"],
        "VPC Peering": ["vpc peering", "peering connection"],
        "NAT Gateway": ["nat gateway", "nat instance"],
        "Internet Gateway": ["internet gateway", "igw"],
        "VPC Endpoints": ["gateway endpoint", "interface endpoint", "privatelink"],
        "Route 53": ["route 53", "route53", "dns", "hosted zone"],
        "CloudFront": ["cloudfront", "cdn", "edge location"],
        "Global Accelerator": ["global accelerator"],
        "Direct Connect": ["direct connect", "dx ", "dedicated connection"],
        "Site-to-Site VPN": ["site-to-site vpn", "vpn tunnel", "customer gateway"],
        "Network Firewall": ["network firewall", "firewall rule"],
        "Security Groups": ["security group"],
        "NACLs": ["nacl", "network acl"],
        "VPC Flow Logs": ["flow log"],
        "Traffic Mirroring": ["traffic mirror"],
        "Reachability Analyzer": ["reachability analyzer"],
        "Elastic Load Balancing": ["load balancer", "alb", "nlb", "elb"],
    }
    
    for service, keywords in service_keywords.items():
        if any(kw in text for kw in keywords):
            services.append(service)
    
    return services if services else ["VPC"]  # Default


def tag_curriculum_file(filepath: Path) -> bool:
    """Add tags to curriculum content.json. Returns True if modified."""
    with open(filepath, "r") as f:
        data = json.load(f)
    
    exam = data.get("exam", "ANS-C01")
    domain_id = data.get("domain_id", "domain_1")
    
    questions = data.get("questions", [])
    if not questions:
        return False
    
    # Skip if already tagged
    if "tags" in questions[0]:
        print(f"  Skipping {filepath.name} (already tagged)")
        return False
    
    for q in questions:
        services = infer_services_from_question(q)
        q["tags"] = {
            "exams": [exam],
            "services": services,
            "domains": {exam: domain_id}
        }
    
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)
    
    print(f"  Tagged {filepath.name}: {len(questions)} questions")
    return True


def main():
    curriculum_dir = Path(__file__).parent.parent / "curriculum"
    
    modified_count = 0
    for exam_dir in curriculum_dir.iterdir():
        if exam_dir.is_dir():
            print(f"\n{exam_dir.name}/")
            for domain_dir in sorted(exam_dir.iterdir()):
                if domain_dir.is_dir():
                    content_file = domain_dir / "content.json"
                    if content_file.exists():
                        if tag_curriculum_file(content_file):
                            modified_count += 1
    
    print(f"\n✓ Tagged {modified_count} curriculum files")


if __name__ == "__main__":
    main()
