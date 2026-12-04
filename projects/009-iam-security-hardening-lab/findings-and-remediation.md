# IAM Findings and Remediation

## Scope

This document records the IAM review and changes made in Project 009. It covers only the identities and policies listed here. It is not a claim that the whole AWS account received a formal security audit.

Each item states what the screenshots show (**Pictured**) and what they do not (**Not pictured**). Figure numbers refer to the screenshots in the [README](README.md).

## Findings and actions

### 1. Excess permissions — `k.smith`

- **Finding (reported):** member of the administrator group, plus separate EC2, S3 and IAM full-access policies that duplicated `AdministratorAccess`.
- **Action (reported):** removed from the group; user kept for possible future lab use.
- **Result:** the user no longer inherits the group's permissions and was not given a replacement permission set.
- **Evidence:** **Not pictured.** No screenshot shows `k.smith`, its groups or its policies.

### 2. Help Desk permissions — `HelpDesk` group (`l.james`)

- **Finding (reported):** the group had S3 read-only access that the Help Desk scope did not need.
- **Action (reported):** removed the S3 read-only policy; kept EC2 read-only and IAM read-only.
- **Evidence:** **Pictured (Fig. 1):** the group now has two policies, `AmazonEC2ReadOnlyAccess` and `IAMReadOnlyAccess`, and no S3 policy. **Not pictured:** the earlier state, the removal action, and `l.james`'s membership.

### 3. Redundant administrator group policies — `CLoudAdmins`

- **Finding (reported):** the group carried `AdministratorAccess` plus separate EC2, S3 and IAM full-access policies.
- **Action:** removed the separate policies; kept `AdministratorAccess`.
- **Evidence:** **Pictured (Fig. 3):** a "Policies removed" banner and one remaining policy, `AdministratorAccess`. **Not pictured:** which policies were removed.
- **Note:** the group's name in the account is `CLoudAdmins` (capital L). `AdministratorAccess` is still a broad permission and should go only to trusted administrators who need it.

### 4. Stale, narrowly scoped training policy — `ubuntu-tech-training-bucket`

- **Finding (reported):** a customer-managed policy allows list and read on a training bucket that no longer exists. It is associated with the Interns group / `intern.01`.
- **Action:** left in place for possible future training use.
- **Evidence:** **Pictured (Fig. 2):** the policy allows `s3:ListBucket` on `arn:aws:s3:::training-bucket` and `s3:GetObject` (second statement partly cut off). **Not pictured:** that the bucket is deleted, and which identity the policy is attached to.
- **Risk:** if a bucket with the same name is created later in the account, the permissions could apply to it. Review or remove the policy before recreating that bucket.

## Administrative access hardening

- Created IAM user `aws.admin` with console access. **Pictured (Fig. 4).**
- Initial state was *Enabled without MFA*; the user belongs to `CLoudAdmins` and has `AdministratorAccess` through it. A second policy, `IAMUserChangePassword`, is attached directly. **Pictured (Fig. 4).**
- A passkey MFA device was assigned; console access then showed *Enabled with MFA*. **Pictured (Fig. 5).**
- No access key is shown on the summary (only "Create access key"). **Pictured (Figs. 4, 5).**
- *Last console sign-in* reads **Never** in both screenshots, so use of `aws.admin` is **not pictured**.
- Root-account MFA and the absence of root access keys are **not pictured**.

## S3 read-only implementation

Created:

- IAM policy `SecurityLab1-S3ReadOnly` (Figs. 8, 12)
- IAM group `SecurityLab1-Readers` (Figs. 9, 16)
- IAM user `lab.reader` (Figs. 10, 11)
- Bucket `drexzw-security-lab-2026-12-01` with test object `lab-note.txt`, 74.0 B (Figs. 6, 7, 13)

The policy was attached to the group and `lab.reader` was placed in the group (Figs. 9, 11, 16).

`lab.reader` details as pictured:

- Custom password, **no forced reset at first sign-in** (Fig. 10).
- Console access **enabled without MFA** (Fig. 11).
- 12-hour sign-in duration (Fig. 10).
- No access key shown on the summary (Fig. 11).
- Permissions come from `SecurityLab1-Readers` only, per the review page (Fig. 10). The user's own Permissions tab is **not pictured**.

Bucket Block Public Access and default encryption settings are **not pictured**.

### Permission design (final policy, Fig. 12)

| Statement `Sid` | Action | Resource | Purpose |
|---|---|---|---|
| `AllowListLabBucket` | `s3:ListAllMyBuckets` | `*` | Shows bucket names in the S3 console |
| `AllowReadLabObjects` | `s3:GetObject` | `arn:aws:s3:::drexzw-security-lab-2026-12-01/*` | Read objects in the lab bucket |
| `AllowListObjectsInBuckets` | `s3:ListBucket` | `arn:aws:s3:::drexzw-security-lab-2026-12-01` | List objects in the lab bucket |

The policy was first created **without** `s3:ListAllMyBuckets` (Fig. 8) and updated to include it (Fig. 12). The reason for the update is not pictured.

`s3:ListAllMyBuckets` on `*` is account-wide bucket-**name** visibility. The other two statements are scoped to the lab bucket. The policy does not hide other bucket names. The `Sid` values do not match what their statements do and are worth renaming.

## Validation results

Tests were run signed in as `lab.reader`.

| Test | Result | Evidence |
|---|---|---|
| View bucket names | Not evidenced | **Not pictured** |
| List objects in the lab bucket | Not evidenced | **Not pictured** |
| Open `lab-note.txt` | Properties page loaded | Fig. 13. Opening or downloading the contents is **not pictured** |
| Upload an object | Failed | Fig. 14 ("Upload failed"; error column **not pictured**) |
| Delete an object | Failed | Fig. 15 ("Failed to delete objects"; console also notes the user lacks `s3:GetBucketVersioning`) |

The failed upload and delete are consistent with a policy that grants no `s3:PutObject` or `s3:DeleteObject`. The final state of the reader group (one user, one policy) is shown in Fig. 16.

## Follow-up considerations

- Capture the missing evidence: bucket list view, object list, object contents opened, and the Error column for the failed upload and delete.
- Remove `s3:ListAllMyBuckets` if account-wide bucket-name visibility is not needed.
- Rename the policy `Sid` values so they match their actions.
- Require a password reset and MFA for any console user beyond a short-lived lab account.
- Review the stale training-bucket policy before recreating a bucket with that name.
- Keep administrator group membership to users who need it.
- Perform and capture cleanup separately; it is not pictured.
