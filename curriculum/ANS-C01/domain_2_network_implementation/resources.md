# Domain 2: Network Implementation - Resources

## AWS Documentation

### Direct Connect
- [AWS Direct Connect User Guide](https://docs.aws.amazon.com/directconnect/latest/UserGuide/)
- [Direct Connect Virtual Interfaces](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html)
- [Direct Connect Gateway](https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways.html)
- [Direct Connect Resiliency Recommendations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/resilience-rec.html)
- [LAG (Link Aggregation Groups)](https://docs.aws.amazon.com/directconnect/latest/UserGuide/lags.html)

### Site-to-Site VPN
- [AWS Site-to-Site VPN User Guide](https://docs.aws.amazon.com/vpn/latest/s2svpn/)
- [VPN Tunnel Options](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html)
- [Accelerated Site-to-Site VPN](https://docs.aws.amazon.com/vpn/latest/s2svpn/accelerated-vpn.html)
- [VPN with Transit Gateway](https://docs.aws.amazon.com/vpn/latest/s2svpn/your-cgw.html#transit-gateway-vpn)

### PrivateLink
- [AWS PrivateLink Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/)
- [VPC Endpoint Services](https://docs.aws.amazon.com/vpc/latest/privatelink/endpoint-services-overview.html)
- [Interface Endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpce-interface.html)
- [Gateway Load Balancer Endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpce-gateway-load-balancer.html)

### Hybrid DNS
- [Route 53 Resolver](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html)
- [Resolver Endpoints](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-getting-started.html)
- [Forwarding Rules](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-rules-managing.html)

## Whitepapers

- [Hybrid Connectivity](https://docs.aws.amazon.com/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html)
- [AWS Direct Connect Resiliency Toolkit](https://aws.amazon.com/directconnect/resiliency-recommendation/)
- [Building a Scalable and Secure Multi-VPC Network](https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/)

## Blog Posts

- [Simulating Site-to-Site VPN with strongSwan](https://aws.amazon.com/blogs/networking-and-content-delivery/simulating-site-to-site-vpn-customer-gateways-strongswan/)
- [How to Monitor AWS Direct Connect](https://aws.amazon.com/blogs/networking-and-content-delivery/how-to-monitor-aws-direct-connect/)
- [Centralized Egress with PrivateLink](https://aws.amazon.com/blogs/networking-and-content-delivery/reduce-cost-and-increase-security-with-amazon-vpc-endpoints/)

## Key Limits to Know

| Service | Limit | Notes |
|---------|-------|-------|
| Direct Connect connections per region | 10 | Soft limit |
| VIFs per Direct Connect connection | 50 | Private + Public + Transit |
| VPN tunnels per VPN connection | 2 | For redundancy |
| VPN connections per VGW | 10 | |
| VPN connections per TGW | 5,000 | Part of TGW attachment limit |
| Interface Endpoints per VPC | 50 | Soft limit |
| Endpoint services per region | 20 | Soft limit |

## BGP Concepts for ANS-C01

### Route Advertisement
- **AS Path**: Sequence of AS numbers a route has traversed
- **AS Path Prepending**: Add your ASN multiple times to make a path less preferred
- **MED (Multi-Exit Discriminator)**: Suggests preferred entry point to your AS
- **Local Preference**: Controls outbound path selection (higher = preferred)

### AWS BGP Defaults
- AWS ASN options: Public ASN or 64512-65534 (private)
- AWS advertises VPC CIDRs over BGP
- On-prem should advertise summarized routes when possible
- Longest prefix match determines routing

## Key Concepts to Master

1. **Direct Connect Architecture**
   - Private VIF vs Public VIF vs Transit VIF
   - Direct Connect Gateway for multi-region
   - LAG for redundancy and bandwidth aggregation

2. **VPN Design**
   - VGW-based vs TGW-based VPN
   - ECMP with Transit Gateway
   - Accelerated VPN use cases

3. **Hybrid DNS**
   - Route 53 Resolver endpoints (inbound/outbound)
   - Forwarding rules for on-prem resolution
   - Shared resolver rules via RAM

4. **PrivateLink Patterns**
   - When to use PrivateLink vs VPC peering
   - NLB requirement for endpoint services
   - Cross-account and cross-region considerations
