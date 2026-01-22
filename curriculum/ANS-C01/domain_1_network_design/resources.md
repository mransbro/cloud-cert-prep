# Domain 1: Network Design - Resources

## AWS Documentation

### VPC & Networking Fundamentals
- [Amazon VPC User Guide](https://docs.aws.amazon.com/vpc/latest/userguide/)
- [VPC Sizing and CIDR Blocks](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html)
- [Route Tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html)
- [VPC Endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints.html)

### Transit Gateway
- [Transit Gateway Guide](https://docs.aws.amazon.com/vpc/latest/tgw/)
- [Transit Gateway Design Best Practices](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-best-design-practices.html)
- [Transit Gateway Route Tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html)
- [Transit Gateway Multicast](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-multicast-overview.html)

### Edge Services
- [CloudFront Developer Guide](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/)
- [Global Accelerator Developer Guide](https://docs.aws.amazon.com/global-accelerator/latest/dg/)
- [CloudFront vs Global Accelerator](https://aws.amazon.com/global-accelerator/faqs/)

### DNS
- [Route 53 Developer Guide](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/)
- [Route 53 Routing Policies](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html)
- [Route 53 Health Checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html)
- [Route 53 Application Recovery Controller](https://docs.aws.amazon.com/r53recovery/latest/dg/)

### Load Balancing
- [Elastic Load Balancing Guide](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/)
- [ALB vs NLB vs GWLB](https://aws.amazon.com/elasticloadbalancing/features/)
- [Cross-Zone Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html#cross-zone-load-balancing)

## Whitepapers

- [Building a Scalable and Secure Multi-VPC Network](https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/building-scalable-secure-multi-vpc-network-infrastructure.html)
- [AWS Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/)
- [Hybrid Connectivity](https://docs.aws.amazon.com/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html)

## Blog Posts

- [10 Study Areas for ANS-C01](https://aws.amazon.com/blogs/training-and-certification/10-study-areas-for-the-aws-certified-advanced-networking-specialty-exam/)
- [One to Many: Evolving VPC Design](https://aws.amazon.com/blogs/architecture/one-to-many-evolving-vpc-design/)
- [Field Notes: Working with Route Tables](https://aws.amazon.com/blogs/architecture/field-notes-working-with-route-tables-in-aws-transit-gateway/)

## Service Limits to Know

| Service | Limit | Notes |
|---------|-------|-------|
| VPCs per region | 5 (soft) | Can increase |
| Subnets per VPC | 200 | |
| Route tables per VPC | 200 | |
| Routes per route table | 50 (soft) | Can increase to 1000 |
| Transit Gateway attachments | 5,000 | |
| Transit Gateway route tables | 20 | |
| CloudFront distributions | 200 | |
| Global Accelerator accelerators | 20 | |

## Key Concepts to Master

1. **VPC Design Patterns**
   - Single VPC vs Multi-VPC
   - Hub-and-spoke vs full mesh
   - When to use VPC peering vs Transit Gateway

2. **Transit Gateway Architecture**
   - Route table association vs propagation
   - Network segmentation strategies
   - Inter-region peering

3. **Edge Optimization**
   - CloudFront for caching
   - Global Accelerator for TCP/UDP optimization
   - When to use each

4. **DNS Design**
   - Public vs private hosted zones
   - Routing policies and use cases
   - Health check configuration
