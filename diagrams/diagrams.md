# Architecture Diagrams

Diagrams of the main systems built in this portfolio. They are drawn from the project READMEs and render on GitHub. Each one names its source project, and the project README holds the evidence and any "not pictured" caveats.

The company's organization chart is in [company-structure.md](../docs/company-structure.md). A written summary of the whole environment is in [architecture.md](../docs/architecture.md).

---

## 1. Static website on S3 (project 003)

```mermaid
flowchart LR
    U["Visitor's browser"] --> E["S3 website endpoint<br/>us-east-2"]
    E --> B["S3 bucket<br/>static website hosting enabled"]
    B --> F1["index.html"]
    B --> F2["style.css"]
    P["Bucket policy<br/>allows s3:GetObject"] -.-> B
```

Without the bucket policy, the endpoint returned 403 Access Denied. Turning off Block Public Access alone was not enough. See the project's troubleshooting notes.

---

## 2. EC2 web server (project 002)

```mermaid
flowchart LR
    A["Administrator"] -- "SSH key pair, port 22" --> SG["Security group<br/>SSH and HTTP only"]
    V["Visitor"] -- "HTTP, port 80" --> SG
    SG --> EC2["Ubuntu Server 24.04 EC2 instance<br/>t2.micro, Apache"]
```

---

## 3. EBS storage (project 004)

```mermaid
flowchart TB
    subgraph AZ["Availability Zone us-east-2c"]
        EC2["Ubuntu EC2 instance"] --- EBS["EBS volume<br/>ext4, mounted at /mnt/ebs-data<br/>persistent through /etc/fstab"]
    end
```

The EBS volume must be in the same Availability Zone as the instance. A volume first created in `us-east-2a` could not be attached to an instance in `us-east-2c`.

---

## 4. CloudWatch monitoring and alerting (project 005)

```mermaid
flowchart TB
    EC2["Ubuntu EC2 instance<br/>ubuntu-web-server"] -- "CPUUtilization" --> CW["Amazon CloudWatch"]
    CW --> D["Dashboard<br/>Ubuntu-EC2-High-CPU"]
    CW --> AL["Alarm<br/>CPU above 70%"]
    AL -- "state change" --> SNS["Amazon SNS topic"]
    SNS --> M["Email alert"]
```

---

## 5. Highly available web tier (project 006)

```mermaid
flowchart TB
    I(("Internet")) --> ALB["Application Load Balancer<br/>ubuntu-tech-alb"]
    subgraph VPC["VPC ubuntu-tech-vpc 10.0.0.0/16"]
        ALB --> TG["Target group<br/>ubuntu-tech-web-tg, HTTP 80"]
        TG --> W1["Web server 01<br/>Public subnet A, 10.0.0.0/24<br/>AZ-A"]
        TG --> W2["Web server 02<br/>Public subnet B, 10.0.1.0/24<br/>AZ-B"]
    end
```

The load balancer uses security group `ubuntu-tech-alb-sg`. The web servers use `ubuntu-tech-web-sg`, which accepts HTTP from the load balancer's group.

---

## 6. Auto Scaling group behind the load balancer (project 007)

```mermaid
flowchart TB
    LT["Launch Template<br/>Ubuntu AMI, t3.micro, user data installs Apache"] --> ASG
    subgraph ASG["Auto Scaling Group: min 2, desired 2, max 4"]
        I1["EC2 web server"]
        I2["EC2 web server"]
    end
    ASG -- "registers instances" --> TG["Existing ALB target group"]
    ALB["Application Load Balancer"] --> TG
    I(("Internet")) --> ALB
```

Health checks use both EC2 and the load balancer.

---

## 7. Database in private subnets with Secrets Manager (project 008)

```mermaid
flowchart LR
    subgraph VPC["VPC ubuntu-tech-vpc"]
        subgraph PUB["Public subnets"]
            EC2["EC2 instance<br/>postgresql-client"]
        end
        subgraph PRIV["Private subnets, us-east-2a and 2b"]
            RDS[("RDS PostgreSQL<br/>ubuntu-tech-rds<br/>no public access")]
        end
        EC2 -- "TCP 5432, TLS<br/>allowed by ubuntu-tech-rds-sg" --> RDS
    end
    EC2 -. "IAM role<br/>read-only secret access" .-> SM["AWS Secrets Manager<br/>database password"]
```

---

## 8. Serverless account audit (project 010)

```mermaid
flowchart TB
    CSV["Employee CSV"] -- "upload" --> IN["S3 bucket: incoming/"]
    IN -- "object-created event" --> L["Lambda<br/>AccountAuditProcessor"]
    L -- "success: JSON report" --> OUT["S3 bucket: reports/"]
    L -- "failure: logged, next file continues" --> ERR["errors list in the result"]
    R["Execution role<br/>AccountAuditLambdaExecutionRole"] -. "assumed by Lambda" .-> L
```

Input and output use separate prefixes so a report cannot trigger the function again.

---

## 9. IAM groups and users after the review (projects 001 and 009)

```mermaid
flowchart LR
    AD["aws.admin<br/>passkey MFA"] --> CA["CLoudAdmins<br/>AdministratorAccess"]
    LJ["l.james-helpdesk"] --> HD["HelpDesk<br/>AmazonEC2ReadOnlyAccess<br/>IAMReadOnlyAccess"]
    LR["lab.reader"] --> RG["SecurityLab1-Readers<br/>SecurityLab1-S3ReadOnly"]
```

This shows the IAM relationships documented in project 009. The training-bucket policy is associated with Interns / `intern.01` in the project documentation, but its group attachment and user membership are not pictured, so that relationship is intentionally omitted from this diagram.
