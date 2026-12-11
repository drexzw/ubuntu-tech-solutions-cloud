# Architecture

This page summarizes how the AWS environment in this portfolio fits together. Diagrams for each part are in [diagrams/diagrams.md](../diagrams/diagrams.md). The company's organization chart is in [company-structure.md](company-structure.md).

Every detail below comes from the project READMEs. Where a project's own README marks something as not pictured, that caveat stays with it in the project, not here. See the project write-ups for the evidence behind each item.

## Environment at a glance

| Item | Detail | Project |
|---|---|---|
| Region | `us-east-2` (US East, Ohio) | 004, 008, 009 |
| VPC | `ubuntu-tech-vpc`, `10.0.0.0/16` | 006, used again in 008 |
| Public subnets | `10.0.0.0/24` and `10.0.1.0/24`, in two Availability Zones | 006 |
| Internet access | Internet Gateway `ubuntu-tech-igw`, with a public route table sending `0.0.0.0/0` to it | 006 |
| Private database subnets | Two private subnets in `us-east-2a` and `us-east-2b`, with their own route table `ubuntu-tech-db-private-rt` | 008 |

## Layers

### Identity and access (001, 009)

IAM groups for cloud administrators, Help Desk staff and interns control who can do what. Permissions are attached to groups rather than to individual users. Project 009 later reviewed the account, removed redundant permissions, added a dedicated administrator with MFA, and built a read-only S3 model for one test user.

### Compute and storage (002, 003, 004)

- **002:** an Ubuntu Server EC2 instance (`t2.micro`) reached over SSH with a key pair and serving a page through Apache, behind a security group that opens only SSH and HTTP.
- **003:** a static website served directly from an S3 bucket through its website endpoint.
- **004:** an EBS volume attached, formatted (`ext4`), mounted at `/mnt/ebs-data` and made persistent through `/etc/fstab`. A volume created in the wrong Availability Zone could not be attached and had to be recreated in the instance's zone.

### Monitoring (005)

CloudWatch collects the instance's `CPUUtilization` metric. A dashboard and an alarm (threshold above 70%) sit on top of it, and the alarm notifies an email address through an SNS topic.

### Availability and scaling (006, 007)

Two Apache web servers in separate Availability Zones sit behind an Application Load Balancer (`ubuntu-tech-alb`) and a target group (`ubuntu-tech-web-tg`). Project 007 builds on the load-balanced web-tier design by provisioning a Launch Template and an Auto Scaling Group (minimum 2, desired 2, maximum 4) registered to the same target group, with EC2 and load balancer health checks.

### Database and secrets (008)

An RDS PostgreSQL instance (`ubuntu-tech-rds`, `db.t4g.micro`, single-AZ in `us-east-2a`) lives in the private subnets with no public access. Its security group accepts port 5432 only from specific EC2 security groups. The database password is stored in AWS Secrets Manager, and an EC2 instance reads it through a scoped IAM role. The connection uses TLS.

### Serverless automation (010)

An S3 bucket with two prefixes triggers a Lambda function (`AccountAuditProcessor`) when a CSV lands in `incoming/`. The function writes a JSON report to `reports/`. It runs under a dedicated execution role (`AccountAuditLambdaExecutionRole`) whose trust policy allows `lambda.amazonaws.com`.

## How the projects relate

- 006 creates the VPC and the load-balanced web tier. 007 builds on it, and 008 reuses the same VPC.
- 001 defines the groups that 009 later reviews and tightens.
- 002 to 005 are single-resource labs. Their READMEs describe each build on its own.
