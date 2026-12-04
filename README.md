# Ubuntu Tech Solutions — Cloud Infrastructure Portfolio

## Overview

Ubuntu Tech Solutions is a simulated managed IT services company built to practice hands-on AWS cloud administration, infrastructure management, security, and IT support skills.

This repository documents the design, deployment, troubleshooting, and monitoring of the company's AWS environment — from identity management and compute infrastructure through networking, high availability, managed databases, security hardening, and serverless automation.

Each project is documented as a practical technical engagement. Depending on the project, documentation includes the business problem, implementation, configuration decisions, troubleshooting, findings, remediation, and screenshot evidence.

## Company Profilese

|                    |                                                    |
| ------------------ | -------------------------------------------------- |
| **Industry**       | Managed IT Services                                |
| **Cloud Provider** | Amazon Web Services                                |
| **Role**           | Junior Cloud Administrator / IT Support Technician |
| **Current Stage**  | Startup → Cloud Migration                          |

## Projects Completed

| #   | Project                                                                   | Focus                                                                                | Status   |
| --- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | -------- |
| 001 | [Employee Identity & Access Management](./projects/001-iam)               | IAM users, groups, least-privilege policies                                          | Complete |
| 002 | [EC2 Deployment Lab](./projects/002-ec2-deployment-lab)                   | Ubuntu EC2, SSH, Apache web server deployment                                        | Complete |
| 003 | [S3 Static Website Hosting](./projects/003-s3-static-website-lab-hosting) | S3 bucket configuration, public access, static hosting                               | Complete |
| 004 | [EBS Storage Management Lab](./projects/004-ebs-storage-lab)              | EBS volumes, Linux mounting, Availability Zone troubleshooting                       | Complete |
| 005 | [CloudWatch Monitoring Lab](./projects/005-cloudwatch-monitoring-lab)     | CloudWatch alarms, SNS alerting, incident response                                   | Complete |
| 006 | [Highly Available Web Application](./projects/006-load-balancer-lab)      | Application Load Balancer, multi-AZ EC2, health checks                               | Complete |
| 007 | [Auto Scaling Web Application Lab](./projects/007-auto-scaling-lab)       | Launch Templates, Auto Scaling Groups, ALB integration                               | Complete |
| 008 | [RDS PostgreSQL Database Lab](./projects/008-rds-lab)                     | Managed RDS PostgreSQL, private subnets, Secrets Manager, IAM roles                  | Complete |
| 009 | [IAM Security Hardening Lab](./projects/009-iam-security-hardening-lab)   | IAM policy review, permission cleanup, MFA, S3 read-only access validation           | Complete |
| 010 | [AWS Account Audit Tool](./projects/010-aws-account-audit-tool)           | S3-triggered Lambda processing, Python CSV auditing, JSON reports, failure isolation | Complete |

Each project folder contains its own `README.md` with the project write-up. Additional documentation may include command references, troubleshooting notes, findings and remediation, policy files, sample data, and screenshot evidence.

## Skills Demonstrated Across This Repository

| Category                            | Skills                                                                                                                                                    |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Identity & Access Management**    | IAM users, groups and policies, least-privilege access, role separation, MFA, IAM roles for EC2-to-AWS-service authorization                              |
| **Security & Access Validation**    | IAM policy review, removal of unnecessary permissions, S3 read-only access, authorization testing, access-denied verification                             |
| **Compute**                         | EC2 deployment, Security Groups, SSH key-based access, Apache web server, Launch Templates, Auto Scaling Groups                                           |
| **Storage**                         | S3 static website hosting, bucket policies, S3 object permissions, EBS volume provisioning and mounting                                                   |
| **Networking & High Availability**  | Application Load Balancer, target groups, health checks, multi-AZ deployment, private/public subnet segmentation, route tables                            |
| **Databases & Secrets Management**  | Amazon RDS (PostgreSQL), DB subnet groups, security-group-restricted database access, AWS Secrets Manager for runtime credential retrieval                |
| **Monitoring & Alerting**           | CloudWatch metrics, dashboards and alarms, SNS notifications, incident response                                                                           |
| **Serverless & Automation**         | AWS Lambda, S3 event notifications, event-driven processing, Python automation, CSV parsing, JSON report generation, per-file failure isolation           |
| **Linux Administration**            | Package management, filesystem and mount configuration (`/etc/fstab`), process and CPU troubleshooting (`top`, `stress`), PostgreSQL client configuration |
| **Documentation & Troubleshooting** | Business-problem framing, technical evidence, IT support workflows, root-cause analysis, findings, remediation, and limitations                           |

## Architecture & Company Documentation

- [Company Structure](./docs/company-structure.md) — organizational structure and departmental breakdown for the fictional company
- [Architecture Documentation](./docs/architecture.md)
- [Architecture Diagrams](./diagrams/diagrams.md)

## Repository Structure

```text
ubuntu-tech-solutions-cloud/
├── docs/                                   # Company structure, architecture, security policy
├── diagrams/                               # Supporting diagrams
└── projects/
    ├── 001-iam/                            # IAM identity & access management
    ├── 002-ec2-deployment-lab/             # EC2 + Apache web server deployment
    ├── 003-s3-static-website-lab-hosting/  # S3 static website hosting
    ├── 004-ebs-storage-lab/                # EBS volume provisioning & mounting
    ├── 005-cloudwatch-monitoring-lab/      # CloudWatch monitoring & SNS alerting
    ├── 006-load-balancer-lab/              # Application Load Balancer + multi-AZ EC2
    ├── 007-auto-scaling-lab/               # Launch Templates + Auto Scaling Groups
    ├── 008-rds-lab/                        # RDS PostgreSQL + Secrets Manager + IAM roles
    ├── 009-iam-security-hardening-lab/     # IAM security review and access validation
    └── 010-aws-account-audit-tool/         # S3 + Lambda serverless account auditing
```

## About This Portfolio

This repository is part of a self-directed path from IT support into cloud engineering and DevOps.

The projects are designed to develop practical skills through implementation, testing, troubleshooting, and documentation. They cover foundational cloud administration tasks as well as more involved infrastructure and automation work.

The goal is to build progressively more capable systems, understand the reasoning behind technical decisions, document limitations honestly, and develop the skills needed to contribute effectively in an IT support, cloud support, or junior cloud engineering environment.
