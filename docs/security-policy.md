# Security Policy

**Company:** Ubuntu Tech Solutions (fictional)
**Applies to:** the company's AWS account and the systems built in it
**Owner:** IT Department

> **About this document.** This is a policy for a simulated company, written for the portfolio. It sets out the standards the projects are built to follow. It is **not** a claim that every statement was verified in the lab. The table at the end shows where each standard is demonstrated and what is not pictured in the project evidence.

## 1. Identity and access

1. Access is granted on the principle of least privilege: a person gets only the permissions their role needs.
2. Permissions are assigned to IAM groups, not attached directly to individual users. Any direct attachment is an exception and is recorded.
3. Administrator access is limited to the cloud administrators' group, and day-to-day administration uses a dedicated administrator account rather than shared or personal accounts.
4. Help Desk access is read-only. It exists so staff can see resource status for troubleshooting, not change it.
5. Intern access is limited to training resources and never reaches production infrastructure.
6. Policies that point at resources that no longer exist are reviewed and removed or corrected, because a reused resource name can make an old policy active again.

## 2. Authentication

1. The root user has MFA enabled and has no active access keys.
2. Every user with administrator access has MFA.
3. Console users receive a forced password change at first sign-in and have MFA. Any lab account created without these controls must be documented as an exception and must not be used for ongoing access.
4. The account password policy sets a minimum length, complexity requirements and rotation.
5. Servers are administered over SSH with key pairs, not passwords.

## 3. Network

1. Security groups open only the ports a system needs. For a web server that means SSH for administration and HTTP for web traffic.
2. Where a load balancer fronts web servers, the servers accept web traffic from the load balancer's security group.
3. Databases run in private subnets with public access disabled.
4. A database security group accepts connections only from the specific security groups of the systems that need them, never from a broad IP range.

## 4. Data and secrets

1. Credentials are never hardcoded in scripts or configuration files. Database passwords are stored in AWS Secrets Manager.
2. Systems retrieve secrets through scoped IAM roles, with read-only access to the secrets they need.
3. Connections to databases use TLS with certificate verification.
4. S3 buckets are private by default. A bucket is made publicly readable only to serve approved static website content, and only through an explicit bucket policy that allows `s3:GetObject`.
5. Automated functions get a dedicated execution role limited to the buckets and prefixes they use.

## 5. Monitoring and incident response

1. Production servers are monitored with CloudWatch metrics, and CPU alarms notify IT staff through SNS.
2. Incidents should be documented in a ticketing system with the symptom, investigation, root cause, fix and verification recorded.
3. Documentation states what is evidenced and what is not. Claims without evidence are labeled "not pictured."

## 6. Review

1. IAM groups, users and policies are reviewed periodically. Redundant or unused permissions are removed, and the review is documented with findings and remediation.
2. Test and lab accounts are removed when the work ends, and the removal is recorded.

## 7. Documented exceptions

These exceptions are recorded in the projects and are not examples to copy for real users.

| Exception | Where | Reason |
|---|---|---|
| Test user `lab.reader` created with a custom password, no forced reset and no MFA | [009](../projects/009-iam-security-hardening-lab/) | Short-lived lab account |
| `s3:ListAllMyBuckets` granted on `*` in the read-only policy | [009](../projects/009-iam-security-hardening-lab/) | Lets the console show bucket names. It exposes names only, not contents |
| Public bucket policy on the static website bucket | [003](../projects/003-s3-static-website-lab-hosting/) | A public website needs public read access to its files |

## 8. Where each standard is demonstrated

Use each project's own evidence labels for detail. The caveats column lists what the project documentation marks as not pictured or only described.

| Standard | Demonstrated in | Caveats |
|---|---|---|
| Least privilege, group-based permissions (1.1, 1.2, 1.4, 1.5) | [001](../projects/001-iam/), [009](../projects/009-iam-security-hardening-lab/) | 009: the removal of the Help Desk S3 policy and which policies were removed from the administrators' group are not pictured |
| Dedicated administrator with MFA (1.3, 2.2) | [009](../projects/009-iam-security-hardening-lab/) (`aws.admin`), [001](../projects/001-iam/) (passkey assigned to `k.smith-cloudmain`) | 009: no sign-in as `aws.admin` is pictured. 001: that user's console access is shown as disabled |
| Stale policy review (1.6) | [009](../projects/009-iam-security-hardening-lab/) | The policy was left in place and the risk documented |
| Root MFA and no root access keys (2.1) | [001](../projects/001-iam/), IAM dashboard screenshot 01 | Dashboard security check only |
| Forced reset and MFA for console users (2.3) | [009](../projects/009-iam-security-hardening-lab/) | Shown as an exception for `lab.reader` |
| Account password policy (2.4) | [001](../projects/001-iam/) README | Not pictured |
| SSH key-based access (2.5) | [002](../projects/002-ec2-deployment-lab/) | Described in the README |
| Minimal security groups, load balancer boundary (3.1, 3.2) | [002](../projects/002-ec2-deployment-lab/), [006](../projects/006-load-balancer-lab/) | 006: the ALB security group's inbound HTTP rule is not pictured |
| Private database subnets and restricted database access (3.3, 3.4) | [008](../projects/008-rds-lab/) | The second-instance test does not prove the security group blocks access (see 008) |
| Secrets Manager, scoped role, TLS (4.1 to 4.3) | [008](../projects/008-rds-lab/) | See the 008 README for which steps are pictured |
| Public bucket only for a static site (4.4) | [003](../projects/003-s3-static-website-lab-hosting/) | None noted |
| Dedicated Lambda role limited to its prefixes (4.5) | [010](../projects/010-aws-account-audit-tool/) | The policy JSON is not pictured, and the trust policy is |
| CPU alarm with SNS notification (5.1) | [005](../projects/005-cloudwatch-monitoring-lab/) | None noted |
| Ticket-style documentation and evidence labels (5.2, 5.3) | [005](../projects/005-cloudwatch-monitoring-lab/), [009](../projects/009-iam-security-hardening-lab/), [010](../projects/010-aws-account-audit-tool/) | None noted |
| Periodic review (6.1) | [009](../projects/009-iam-security-hardening-lab/), [010](../projects/010-aws-account-audit-tool/) (role reduced from 3 policies to 2) | The reason for 010's removed policy is not pictured |
| Lab account cleanup (6.2) | [009](../projects/009-iam-security-hardening-lab/) | Cleanup is not pictured, so lab resources should be treated as still present |
