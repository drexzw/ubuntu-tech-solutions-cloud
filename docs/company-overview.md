# Ubuntu Tech Solutions: Company Overview

Ubuntu Tech Solutions is a **fictional managed IT services company** created for this portfolio. It gives each AWS project a realistic business setting: a small company that is moving from basic IT support toward running its own infrastructure in the cloud.

Nothing in this document describes a real organization. Company details are limited to what the projects in this repository need.

## Snapshot

| | |
|---|---|
| **Industry** | Managed IT Services |
| **Cloud provider** | Amazon Web Services |
| **Primary AWS region** | `us-east-2` (US East, Ohio) |
| **Current stage** | Startup → Cloud Migration |
| **Author's role in the scenario** | Junior Cloud Administrator / IT Support Technician |

## What the company does

The company's own website, hosted on S3 in [project 003](../projects/003-s3-static-website-lab-hosting/), describes it as offering "Reliable IT & Cloud Solutions" with three services:

- IT Support
- Cloud Solutions
- Infrastructure Management

## Structure

The full structure is in [company-structure.md](company-structure.md). In short:

| Department | Roles |
|---|---|
| Executive | CEO |
| Information Technology | IT Manager, Cloud Administrator, Help Desk Team, Systems Administrator |
| Development | Software Engineers, QA Engineers |
| Finance | Finance Manager |

## How the company's needs map to the projects

The projects follow the order in which a growing company would meet these needs.

| Business need | Project |
|---|---|
| Give staff the right level of AWS access, and nothing more | [001 Employee Identity & Access Management](../projects/001-iam/) |
| A Linux web server the IT team can administer remotely | [002 EC2 Deployment Lab](../projects/002-ec2-deployment-lab/) |
| A public company web page | [003 S3 Static Website Hosting](../projects/003-s3-static-website-lab-hosting/) |
| Persistent storage for application data | [004 EBS Storage Management Lab](../projects/004-ebs-storage-lab/) |
| Early warning when a server is overloaded | [005 CloudWatch Monitoring Lab](../projects/005-cloudwatch-monitoring-lab/) |
| A web application that survives the loss of one server | [006 Highly Available Web Application](../projects/006-load-balancer-lab/) |
| Servers that are replaced and added automatically | [007 Auto Scaling Web Application Lab](../projects/007-auto-scaling-lab/) |
| A backend database that is not exposed to the internet | [008 RDS PostgreSQL Database Lab](../projects/008-rds-lab/) |
| A review of who can do what in the AWS account | [009 IAM Security Hardening Lab](../projects/009-iam-security-hardening-lab/) |
| A first automated check of employee account records | [010 AWS Account Audit Tool](../projects/010-aws-account-audit-tool/) |

## IT roles and AWS access

The IT department's roles map onto IAM groups in the AWS account (see [project 001](../projects/001-iam/) and [project 009](../projects/009-iam-security-hardening-lab/)):

| Group in the account | Intended use |
|---|---|
| `CLoudAdmins` | Cloud administrators who manage AWS infrastructure |
| `HelpDesk` | Help Desk technicians who view resources for troubleshooting without changing them |
| `Interns` | Interns with access limited to training resources |

The Interns group is intended for access to training resources. Project 009 documents a legacy training-bucket policy, but the bucket no longer exists and the policy's group attachment and user membership are not pictured.

The cloud administrators' group is spelled `CLoudAdmins` (capital L) in the AWS account, and this repository follows that spelling where it refers to the real group.

## Related documents

- [Company Structure](company-structure.md)
- [Architecture](architecture.md) and [Architecture Diagrams](../diagrams/diagrams.md)
- [Security Policy](security-policy.md)
