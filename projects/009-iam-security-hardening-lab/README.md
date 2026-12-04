# 009 — IAM Security Hardening Lab

## Overview

This lab reviews a set of IAM groups and policies in the Ubuntu Tech Solutions AWS account, removes redundant permissions, creates a dedicated administrator with MFA, and builds and tests a read-only S3 access model for a single user.

The work was done in the AWS Management Console, in the `us-east-2` (Ohio) region, across two sessions:

- **25 November 2026** — IAM review and dedicated administrator (Figures 1–5)
- **1 December 2026** — read-only S3 user build and access tests (Figures 6–16)

### How to read the evidence

Every claim below is marked **Pictured** (a screenshot shows it) or **Not pictured** (it is part of the lab work but no screenshot proves it). Where a screenshot shows only part of a claim, the caption says which part.

## Environment

| Resource | Value | Evidence |
|---|---|---|
| Region | `us-east-2` (US East, Ohio) | Pictured (Fig. 13) |
| Dedicated administrator | `aws.admin` | Pictured (Figs. 4, 5) |
| Administrator group | `CLoudAdmins` (capital **L** is how the group is actually named in the account) | Pictured (Fig. 3) |
| Help Desk group | `HelpDesk` | Pictured (Fig. 1) |
| Stale training policy | `ubuntu-tech-training-bucket` (customer managed) | Pictured (Fig. 2) |
| S3 test user | `lab.reader` | Pictured (Figs. 10, 11) |
| Reader group | `SecurityLab1-Readers` | Pictured (Figs. 9, 16) |
| Reader policy | `SecurityLab1-S3ReadOnly` (customer managed) | Pictured (Figs. 8, 12) |
| Test bucket | `drexzw-security-lab-2026-12-01` | Pictured (Fig. 6) |
| Test object | `lab-note.txt`, 74.0 B | Pictured (Figs. 7, 13) |

## 1. IAM review and remediation

| Identity | Finding | Action | Evidence |
|---|---|---|---|
| `HelpDesk` group (user `l.james`) | S3 read access was not needed for the Help Desk scope | S3 read-only policy removed; EC2 and IAM read-only kept | **Pictured:** the group now has exactly two policies, `AmazonEC2ReadOnlyAccess` and `IAMReadOnlyAccess` (Fig. 1). **Not pictured:** the earlier state, the removal itself, and `l.james`'s membership |
| `CLoudAdmins` group | Separate EC2, S3 and IAM full-access policies duplicated `AdministratorAccess` | Redundant policies removed; `AdministratorAccess` kept | **Pictured:** "Policies removed" banner and a single remaining policy, `AdministratorAccess` (Fig. 3). **Not pictured:** which policies were removed |
| `k.smith` | Member of `CloudAdmins`, plus separate EC2, S3 and IAM full-access policies | Removed from the group; user kept for possible future use | **Not pictured** |
| `ubuntu-tech-training-bucket` policy (Interns / `intern.01`) | Grants list/read on a training bucket that no longer exists | Left in place; risk documented | **Pictured:** policy JSON allowing `s3:ListBucket` on `arn:aws:s3:::training-bucket` and `s3:GetObject` (Fig. 2). **Not pictured:** that the bucket is deleted, and that the policy is attached to the Interns group or `intern.01` |

![Figure 1 — HelpDesk group permissions](screenshots/01-helpdesk-group-permissions.png)

*Figure 1 — `HelpDesk` group with two policies attached and no S3 policy.*

![Figure 2 — Training bucket policy JSON](screenshots/02-training-bucket-policy-json.png)

*Figure 2 — Customer-managed policy `ubuntu-tech-training-bucket` (JSON view, first statements).*

![Figure 3 — CLoudAdmins policies removed](screenshots/03-cloudadmins-policies-removed.png)

*Figure 3 — `CLoudAdmins` after cleanup: only `AdministratorAccess` remains.*

These changes cover the identities listed above. They are not a claim that every permission in the account was reviewed.

## 2. Dedicated administrator

`aws.admin` was created on 25 November 2026 for administrative console work.

- **Pictured (Fig. 4):** console access was initially shown as *Enabled without MFA*. The user is in one group (`CLoudAdmins`) and has two policies: `AdministratorAccess` (via the group) and `IAMUserChangePassword` (attached directly).
- **Pictured (Fig. 5):** a passkey MFA device was assigned and console access now reads *Enabled with MFA*.
- **Pictured (Figs. 4, 5):** the summary shows no access key (only a "Create access key" link).
- **Pictured (Figs. 4, 5):** *Last console sign-in* is **Never**, so these screenshots do not show `aws.admin` being used.
- **Not pictured:** root-account MFA, absence of root access keys, and any sign-in as `aws.admin`.

![Figure 4 — aws.admin created without MFA](screenshots/04-aws-admin-created-no-mfa.png)

*Figure 4 — `aws.admin` immediately after creation.*

![Figure 5 — aws.admin passkey MFA assigned](screenshots/05-aws-admin-passkey-mfa-assigned.png)

*Figure 5 — Passkey MFA assigned; console access now "Enabled with MFA".*

## 3. Restricted S3 reader

### Bucket and test object

![Figure 6 — Lab bucket created](screenshots/06-lab-bucket-created.png)

*Figure 6 — Bucket `drexzw-security-lab-2026-12-01` created (0 objects).*

![Figure 7 — lab-note.txt uploaded](screenshots/07-lab-note-upload-succeeded.png)

*Figure 7 — Upload of one 74.0 B file succeeded. The file name is not visible here; Figure 13 shows the same 74.0 B object as `lab-note.txt`.*

**Not pictured:** the Block Public Access setting and default-encryption setting for the bucket.

### Policy, group and user

The first version of `SecurityLab1-S3ReadOnly` contained only two statements: `s3:ListBucket` on the bucket and `s3:GetObject` on the objects in it.

![Figure 8 — Policy created](screenshots/08-s3readonly-policy-created.png)

*Figure 8 — `SecurityLab1-S3ReadOnly` as first created. It does not include `s3:ListAllMyBuckets`.*

![Figure 9 — Group with policy attached](screenshots/09-readers-group-policy-attached.png)

*Figure 9 — `SecurityLab1-Readers` created with the policy attached.*

`lab.reader` was then created with the group as its only permission source.

![Figure 10 — lab.reader review page](screenshots/10-lab-reader-review-and-create.png)

*Figure 10 — Review page: custom password, **Require password reset: No**, 12-hour sign-in duration, permissions through `SecurityLab1-Readers`.*

![Figure 11 — lab.reader created](screenshots/11-lab-reader-created-group-membership.png)

*Figure 11 — `lab.reader` created. Console access is **Enabled without MFA**. Group membership shows `SecurityLab1-Readers` and its policy.*

> **Correction to earlier drafts:** the password was a custom password with no forced reset at first sign-in (Fig. 10), and `lab.reader` has no MFA (Fig. 11). Both are acceptable for a short-lived lab account but should not be copied for real users.

### Policy update

![Figure 12 — Policy updated](screenshots/12-s3readonly-policy-updated.png)

*Figure 12 — "Policy SecurityLab1-S3ReadOnly updated." The policy now has three statements.*

The updated policy (full text in [`policies/s3-readonly-policy.json`](policies/s3-readonly-policy.json)) is:

| Statement `Sid` | Action | Resource |
|---|---|---|
| `AllowListLabBucket` | `s3:ListAllMyBuckets` | `*` |
| `AllowReadLabObjects` | `s3:GetObject` | `arn:aws:s3:::drexzw-security-lab-2026-12-01/*` |
| `AllowListObjectsInBuckets` | `s3:ListBucket` | `arn:aws:s3:::drexzw-security-lab-2026-12-01` |

The reason for the update is **not pictured**. The change adds `s3:ListAllMyBuckets`, which shows bucket names in the S3 console.

Two details worth knowing:

- `s3:ListAllMyBuckets` on `*` reveals the **names** of every bucket in the account. It does not grant access to their contents. A stricter design would omit it and send the user straight to the bucket.
- The `Sid` values are misleading. `AllowListLabBucket` actually grants `ListAllMyBuckets`, and `AllowListObjectsInBuckets` is scoped to one bucket. Renaming them would make the policy easier to read.

## 4. Access validation

The tests were run signed in as `lab.reader` (the username is visible in the top-right corner of Figures 13–15).

| Test | Expected | Evidence | Result |
|---|---|---|---|
| View bucket names | Allowed (`s3:ListAllMyBuckets`) | **Not pictured** | Not evidenced |
| List objects in the lab bucket | Allowed (`s3:ListBucket`) | **Not pictured** | Not evidenced |
| Open `lab-note.txt` | Allowed (`s3:GetObject`) | Fig. 13: object properties page loaded as `lab.reader`. Opening or downloading the contents is **not pictured** | Properties page loaded |
| Upload an object | Denied (no `s3:PutObject`) | Fig. 14: "Upload failed", 0 files succeeded, 1 file failed. The error column is **not pictured** | Failed |
| Delete an object | Denied (no `s3:DeleteObject`) | Fig. 15: "Failed to delete objects", 0 deleted, 1 failed | Failed |

![Figure 13 — lab-note.txt properties as lab.reader](screenshots/13-lab-reader-object-properties.png)

*Figure 13 — Object overview for `lab-note.txt` (74.0 B, `us-east-2`) while signed in as `lab.reader`.*

![Figure 14 — Upload failed](screenshots/14-lab-reader-upload-failed.png)

*Figure 14 — Upload to the lab bucket fails for `lab.reader`.*

![Figure 15 — Delete failed](screenshots/15-lab-reader-delete-failed.png)

*Figure 15 — Delete fails. The console also warns that the user lacks `s3:GetBucketVersioning`, a permission deliberately outside this design.*

### Final state

![Figure 16 — Readers group final state](screenshots/16-readers-group-final-state.png)

*Figure 16 — `SecurityLab1-Readers` with one user and one attached policy, `SecurityLab1-S3ReadOnly`.*

**Not pictured:** `lab.reader`'s own Permissions tab confirming that no policies are attached directly.

## 5. Key lessons

- IAM permissions are cumulative across group memberships and directly attached policies. `aws.admin` shows this: it gets `AdministratorAccess` through its group and `IAMUserChangePassword` directly (Fig. 4).
- Redundant policies make access harder to reason about. `CLoudAdmins` ended with a single policy, `AdministratorAccess` (Fig. 3), which already covers the separate EC2, S3 and IAM full-access policies it reportedly carried (not pictured).
- Listing bucket names, listing a bucket's objects and reading an object are separate S3 permissions. This lab's policy had to be updated to add bucket-name visibility (Figs. 8, 12).
- Negative tests matter: upload and delete both failing (Figs. 14, 15) is what shows the policy is read-only.
- A policy that points at a deleted bucket name can become active again if that name is recreated (Fig. 2).
- Console users should normally get a forced password reset and MFA. Neither was applied to `lab.reader` (Figs. 10, 11).

## 6. Cleanup

**Not pictured.** No screenshot shows the lab resources being removed, so treat `drexzw-security-lab-2026-12-01`, `lab-note.txt`, `lab.reader`, `SecurityLab1-Readers` and `SecurityLab1-S3ReadOnly` as still present until cleanup is performed and captured. Empty the bucket before deleting it, and do not remove `aws.admin` or unrelated users and policies.

## Repository contents

- `README.md` — scenario, implementation, validation, and lessons learned.
- `findings-and-remediation.md` — IAM findings, actions and evidence status.
- `policies/s3-readonly-policy.json` — the `SecurityLab1-S3ReadOnly` policy as deployed.
- `screenshots/` — 16 numbered screenshots in the order they appear above.
