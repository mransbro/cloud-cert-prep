# Domain 4: Network Security, Compliance, and Governance - Resources

## AWS Documentation

### Security Groups and NACLs
- [Security Groups](https://docs.aws.amazon.com/vpc/latest/userguide/security-groups.html)
- [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html)
- [Security Group vs NACL Comparison](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Security.html)

### AWS Network Firewall
- [Network Firewall User Guide](https://docs.aws.amazon.com/network-firewall/latest/developerguide/)
- [Stateless Rule Groups](https://docs.aws.amazon.com/network-firewall/latest/developerguide/stateless-rule-groups.html)
- [Stateful Rule Groups](https://docs.aws.amazon.com/network-firewall/latest/developerguide/stateful-rule-groups.html)
- [Network Firewall Architecture](https://docs.aws.amazon.com/network-firewall/latest/developerguide/architectures.html)
- [TLS Inspection](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html)

### Gateway Load Balancer
- [Gateway Load Balancer Guide](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/)
- [GWLB Endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpce-gateway-load-balancer.html)
- [GENEVE Protocol](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/introduction.html#geneve-encapsulation)

### VPC Endpoints Security
- [Endpoint Policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html)
- [S3 Bucket Policies for VPC Endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html)

### DNSSEC
- [Route 53 DNSSEC](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html)
- [Enabling DNSSEC Signing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec-enable-signing.html)

### Network Access Analyzer
- [VPC Network Access Analyzer](https://docs.aws.amazon.com/vpc/latest/network-access-analyzer/)
- [Creating Access Scopes](https://docs.aws.amazon.com/vpc/latest/network-access-analyzer/getting-started.html)

## Whitepapers

- [Security Best Practices for Your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-best-practices.html)
- [AWS Network Firewall Best Practices](https://docs.aws.amazon.com/network-firewall/latest/developerguide/best-practices.html)

## Blog Posts

- [Deployment Models for AWS Network Firewall](https://aws.amazon.com/blogs/networking-and-content-delivery/deployment-models-for-aws-network-firewall/)
- [Centralized Inspection Architecture with AWS Network Firewall](https://aws.amazon.com/blogs/networking-and-content-delivery/centralized-inspection-architecture-with-aws-gateway-load-balancer-and-aws-transit-gateway/)
- [How to Deploy Gateway Load Balancer](https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-aws-gateway-load-balancer-easy-deployment-scalability-and-high-availability-for-partner-appliances/)

## Security Group vs NACL Quick Reference

| Feature | Security Group | Network ACL |
|---------|---------------|-------------|
| Scope | Instance (ENI) level | Subnet level |
| State | Stateful | Stateless |
| Rules | Allow only | Allow and Deny |
| Evaluation | All rules evaluated | Rules in order |
| Default | Deny all inbound, allow all outbound | Allow all |
| Return traffic | Automatic | Must be explicitly allowed |

## Network Firewall Rule Types

| Rule Type | Use Case | Example |
|-----------|----------|---------|
| Stateless 5-tuple | Fast filtering by IP/port | Block known bad IPs |
| Stateful domain | Domain-based filtering | Allow *.amazonaws.com |
| Stateful Suricata | IPS/IDS patterns | Detect SQL injection |
| TLS inspection | Decrypt and inspect HTTPS | Deep content inspection |

## Gateway Load Balancer Architecture

```
[Application VPC]                    [Appliance VPC]
     │                                    │
     │                              ┌─────┴─────┐
     ▼                              │   GWLB    │
┌─────────────┐    GENEVE          └─────┬─────┘
│ GWLB        │◄──────────────────►      │
│ Endpoint    │                    ┌─────┴─────┐
└─────────────┘                    │ Appliance │
                                   │ Instances │
                                   └───────────┘
```

## Key Endpoint Policies

### Restrict S3 to Specific Bucket
```json
{
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::my-bucket",
        "arn:aws:s3:::my-bucket/*"
      ]
    }
  ]
}
```

### Restrict by Source VPC
```json
{
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:sourceVpc": "vpc-1234567890abcdef0"
        }
      }
    }
  ]
}
```

## Key Concepts to Master

1. **Defense in Depth**
   - Security groups at instance level
   - NACLs at subnet level
   - Network Firewall at VPC perimeter
   - Endpoint policies for AWS services

2. **Network Firewall Deployment**
   - Distributed vs centralized models
   - TLS inspection requirements
   - Rule group ordering and priority
   - Logging and monitoring

3. **Gateway Load Balancer**
   - GENEVE encapsulation
   - Transparent traffic insertion
   - Cross-zone load balancing
   - Appliance health checks

4. **VPC Endpoint Security**
   - Endpoint policies
   - Combined with resource policies
   - Private DNS implications
