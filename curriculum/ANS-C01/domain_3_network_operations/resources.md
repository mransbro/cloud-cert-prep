# Domain 3: Network Management and Operations - Resources

## AWS Documentation

### VPC Flow Logs
- [VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
- [Flow Log Record Fields](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html#flow-logs-fields)
- [Publishing to CloudWatch Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-cwl.html)
- [Publishing to S3](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-s3.html)

### Traffic Mirroring
- [Traffic Mirroring](https://docs.aws.amazon.com/vpc/latest/mirroring/)
- [Traffic Mirror Sessions](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-session.html)
- [Traffic Mirror Filters](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-filters.html)
- [Traffic Mirror Targets](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-targets.html)

### Reachability Analyzer
- [VPC Reachability Analyzer](https://docs.aws.amazon.com/vpc/latest/reachability/)
- [Creating and Analyzing Paths](https://docs.aws.amazon.com/vpc/latest/reachability/getting-started.html)

### Network Monitoring
- [CloudWatch Metrics for VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cloudwatch.html)
- [Network Performance Metrics](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-network-performance-ena.html)
- [Transit Gateway Network Manager](https://docs.aws.amazon.com/vpc/latest/tgwnm/)

## Whitepapers

- [AWS Network Monitoring and Troubleshooting](https://docs.aws.amazon.com/whitepapers/latest/aws-network-monitoring-troubleshooting/)
- [Security Best Practices for Your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-best-practices.html)

## Blog Posts

- [Analyze VPC Flow Logs with Amazon Athena](https://aws.amazon.com/blogs/big-data/analyzing-vpc-flow-logs-with-amazon-athena/)
- [Using Traffic Mirroring for Network Analysis](https://aws.amazon.com/blogs/networking-and-content-delivery/using-vpc-traffic-mirroring-to-monitor-and-secure-your-aws-infrastructure/)
- [Troubleshooting with Reachability Analyzer](https://aws.amazon.com/blogs/networking-and-content-delivery/troubleshoot-network-connectivity-with-vpc-reachability-analyzer/)

## Flow Log Analysis Queries

### Athena Table for Flow Logs (S3)
```sql
CREATE EXTERNAL TABLE IF NOT EXISTS vpc_flow_logs (
  version int,
  account_id string,
  interface_id string,
  srcaddr string,
  dstaddr string,
  srcport int,
  dstport int,
  protocol bigint,
  packets bigint,
  bytes bigint,
  start bigint,
  end bigint,
  action string,
  log_status string
)
PARTITIONED BY (dt string)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ' '
LOCATION 's3://your-bucket/AWSLogs/your-account-id/vpcflowlogs/your-region/'
TBLPROPERTIES ("skip.header.line.count"="1");
```

### Common Queries
```sql
-- Top rejected traffic sources
SELECT srcaddr, COUNT(*) as reject_count
FROM vpc_flow_logs
WHERE action = 'REJECT'
GROUP BY srcaddr
ORDER BY reject_count DESC
LIMIT 20;

-- Traffic by destination port
SELECT dstport, SUM(bytes) as total_bytes
FROM vpc_flow_logs
WHERE action = 'ACCEPT'
GROUP BY dstport
ORDER BY total_bytes DESC;
```

## CloudWatch Insights Queries

```
-- Rejected traffic by source
fields @timestamp, srcAddr, dstAddr, dstPort, action
| filter action = "REJECT"
| stats count() by srcAddr
| sort count desc
| limit 20

-- Traffic volume by interface
fields @timestamp, interfaceId, bytes
| stats sum(bytes) as totalBytes by interfaceId
| sort totalBytes desc
```

## Key Metrics to Monitor

| Metric | Service | What it indicates |
|--------|---------|-------------------|
| NetworkPacketsIn/Out | EC2 | Network utilization |
| NetworkIn/Out | EC2 | Bytes transferred |
| BytesProcessed | NLB | Load balancer throughput |
| HealthyHostCount | ALB/NLB | Target health |
| PacketDropCount | TGW | Dropped packets at gateway |
| BytesDropCount | TGW | Dropped bytes at gateway |

## Key Concepts to Master

1. **Flow Log Analysis**
   - Log format and field meanings
   - Aggregation intervals (1 min vs 10 min)
   - Cost optimization (S3 vs CloudWatch)
   - Querying with Athena and Insights

2. **Traffic Mirroring**
   - VXLAN encapsulation
   - Filter configuration
   - Target types (NLB, GWLB, ENI)
   - Bandwidth considerations

3. **Reachability Analyzer**
   - Deterministic vs actual traffic testing
   - Supported path components
   - Interpreting analysis results

4. **Troubleshooting Methodology**
   - Start with Reachability Analyzer for path issues
   - Use Flow Logs for traffic visibility
   - Use Traffic Mirroring for deep packet inspection
