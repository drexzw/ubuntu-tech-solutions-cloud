# AWS Account Audit Tool

**A serverless, event-driven employee-account auditing tool built with Amazon S3, AWS Lambda, IAM and Python.**

Drop an employee CSV into S3, let Lambda audit every record, and get a JSON report back in S3.

> **How to read the evidence labels.** Claims in this README are tagged by how they are supported:
> **Pictured** means a screenshot in [`screenshots/`](screenshots/) shows it.
> **In source** means it is visible in [`src/lambda-function.py`](src/lambda-function.py) or [`sample-data/`](sample-data/).
> **Not pictured** means it is part of the build as the author describes it, but no screenshot in this repo shows it.
> A full table is in [Section 11](#11-evidence-summary).

---

## 1. Project Overview

Organizations keep employee records (names, usernames, departments, account status) in spreadsheets and CSV exports. Checking those records by hand is repetitive, and mistakes slip through.

This project automates a first pass over that data. A CSV uploaded to an S3 bucket triggers a Lambda function that checks each record for common problems and writes a structured JSON report back to the same bucket.

It was built to practise how AWS services work together for IT automation: event-driven design, least-privilege IAM, Python, and error handling.

**Scope:** the tool audits employee records supplied as CSV files. It does **not** connect to Active Directory, AWS IAM identities, or an HR system.

## 2. The Problem

When employee records are maintained manually, issues like these go unnoticed:

- Missing usernames, names or departments
- Duplicate usernames
- Accounts marked inactive
- Inconsistent records

## 3. Architecture

```text
 Employee CSV
      |  upload
      v
 S3 bucket ---- incoming/
      |
      |  S3 "object created" event
      v
 AWS Lambda  (AccountAuditProcessor)
      |  get_object -> audit_employees()
      |
      +-- success --> reports/<file-name>.json   (and listed in successful_files)
      |
      +-- failure --> logged, recorded in errors, next file continues
```

| Service | Purpose | Evidence |
|---|---|---|
| Amazon S3 | Holds incoming CSVs and generated JSON reports | Pictured (01, 02, 03) |
| AWS Lambda | Runs the audit logic | Pictured (04); function name and runtime settings not pictured |
| AWS IAM | Execution role, permissions and trust | Pictured (05, 06, 07) |
| Amazon CloudWatch | Lambda execution logs | Not pictured. The role has the AWS-managed logging policy (05, 06) and the Lambda result card has a `logs` link (04), but no log output is shown |

### One bucket, two prefixes

The bucket has two top-level folders: `incoming/` for input and `reports/` for output. The bucket name is visible in the screenshots.

![S3 bucket root showing the incoming/ and reports/ folders](screenshots/s3/01-bucket-structure.png)
*Screenshot 01: bucket root with `incoming/` and `reports/`. **Pictured.***

### Preventing a trigger loop

Keeping input and output in separate prefixes matters: if reports landed in the watched location, each report would trigger the function again.

- **In source:** the handler skips any object whose key does not start with `incoming/` or does not end in `.csv`.
- **Not pictured:** the author describes the S3 event notification as also filtered by the `incoming/` prefix and `.csv` suffix. No screenshot shows the notification configuration.

## 4. How the Application Works

**In source.**

1. A CSV is uploaded into `incoming/`.
2. S3 emits an object-created event that invokes the Lambda function.
3. The handler reads the bucket name and object key from each event record (the key is URL-decoded with `unquote_plus`).
4. Keys outside `incoming/` or not ending in `.csv` are skipped.
5. The CSV is downloaded with `get_object` and decoded as UTF-8.
6. `audit_employees()` reads it with `csv.DictReader` and checks every row.
7. The result is serialized to indented JSON.
8. The report is written to `reports/<csv-name-without-extension>.json`.
9. The handler returns a summary: `successful_files`, `errors`, `successful_count`, `failed_count`.

### Input

![S3 incoming/ folder containing employees.csv](screenshots/s3/02-incoming-folder-employees-csv.png)
*Screenshot 02: `incoming/` holding `employees.csv` (246.0 B, last modified Nov 25, 2026, 21:58:31 UTC-07:00). **Pictured.***

### Output

![S3 reports/ folder containing employees.json](screenshots/s3/03-reports-folder-employees-json.png)
*Screenshot 03: `reports/` holding `employees.json` (1.3 KB, last modified Dec 2, 2026, 20:49:31 UTC-07:00). **Pictured.***

The report name follows the input name (`employees.csv` becomes `employees.json`), as the code predicts.

**What the timestamps do and don't show.** The CSV was last modified on Nov 25 and the report on Dec 2. The report's timestamp is consistent with the manual Lambda test shown in Screenshot 04 (see Section 6), which was captured a few minutes later. These screenshots therefore show the tool working end to end, but they do not on their own show an upload automatically triggering the function. That run is **Not pictured**.

## 5. Audit Checks and a Sample Run

### Checks

**In source.** Values are trimmed with `strip()` before checking. The expected CSV columns are `name`, `username`, `status`, `department`.

| Finding | Triggered when |
|---|---|
| `Missing username` | `username` is empty |
| `Duplicate username` | the (trimmed) username was already seen earlier in the same file |
| `Missing name` | `name` is empty |
| `Missing department` | `department` is empty |
| `Inactive account` | `status` equals `inactive` (case-insensitive) |
| `No findings` | none of the above |

### Sample data

`sample-data/employees.csv` contains nine rows, deliberately seeded with problems. The findings below were produced by running `audit_employees()` locally against that file (**In source**). The contents of the S3 report itself are **Not pictured**, but its 1.3 KB size in Screenshot 03 is consistent with this output (1,379 bytes).

| # | Row (name, username, status, department) | Finding |
|---|---|---|
| 1 | Sarah, sjohnson, active, HR | No findings |
| 2 | John, jmoyo, inactive, IT | Inactive account |
| 3 | Mary, mmoyo, active, Finance | No findings |
| 4 | David, dchirwa, inactive, IT | Inactive account |
| 5 | Peter, *(blank)*, active, IT | Missing username |
| 6 | Lucy, lmoyo, active, *(blank)* | Missing department |
| 7 | *(blank)*, jsmith, active, IT | Missing name |
| 8 | David, ` sjohnson `, IT, Active | Duplicate username |
| 9 | Sarah, sjohnson, active, HR | Duplicate username |

Row 8 is worth a closer look. Its `status` and `department` values are swapped (`IT` sits in the status column, `Active` in the department column) and its username has stray spaces. The tool catches the duplicate because it trims whitespace, but it does not notice the swapped values. That is a known gap (see Section 9).

### Report format

First two records of the locally generated report (truncated):

```json
{
    "total_records": 9,
    "results": [
        {
            "employee": "Sarah: sjohnson: HR: active",
            "findings": [
                "No findings"
            ]
        },
        {
            "employee": "John: jmoyo: IT: inactive",
            "findings": [
                "Inactive account"
            ]
        }
        ...
    ]
}
```

## 6. Error Handling and Failure Isolation

**In source.** Each file is processed inside its own `try/except`. If a file fails, the handler records the file name and error message in `errors`, prints it to the log, and moves on to the next record. After the loop it adds `successful_count` and `failed_count` to the summary.

Without this, one bad file in a batch could abort the whole invocation.

### The test

A two-record Lambda test event was used (the event JSON itself is **Not pictured**):

| File | Expected outcome |
|---|---|
| `incoming/does-not-exist.csv` | Failure captured |
| `incoming/employees.csv` | Processed normally |

![Lambda test result showing one successful file and one captured error](screenshots/lambda/04-failure-isolation-test-response.png)
*Screenshot 04: Lambda test execution, status "succeeded". **Pictured.***

What the screenshot shows:

- The function **succeeded** with `statusCode: 200`.
- `successful_files` lists `incoming/employees.csv`.
- `errors` lists `incoming/does-not-exist.csv` with an `AccessDenied` error from the `GetObject` operation.
- Duration 452.74 ms, billed duration 919 ms, version `$LATEST`.

What it does not show: the `successful_count` and `failed_count` values (scrolled out of view) and the full error text (cut off). The author's notes report 1 success and 1 failure, which matches the two lists visible here.

### Why `AccessDenied` and not "not found"

The author attributes this to the role lacking `s3:ListBucket`. That is standard S3 behaviour: when a caller can read objects but cannot list the bucket, a request for a missing key returns `AccessDenied` instead of `NoSuchKey`. The cut-off message in Screenshot 04 does not confirm this detail, so treat it as **Not pictured**. It is consistent with the narrow permissions in Section 7.

## 7. Security and IAM Configuration

The function runs under a dedicated execution role, **`AccountAuditLambdaExecutionRole`** (name **Pictured** in 05, 06 and 07). The role's "Last activity" indicator reads 8 minutes ago in Screenshot 05 and 15 minutes ago in Screenshot 07, which shows the role had recently been used.

### Permissions: before and after a review

![IAM role with three permission policies](screenshots/iam/05-role-permissions-before-cleanup.png)
*Screenshot 05: the role with **3** policies. **Pictured.***

![IAM role with two permission policies](screenshots/iam/06-role-permissions-after-cleanup.png)
*Screenshot 06: the same role after cleanup, with **2** policies. **Pictured.***

| Policy | Type | In 05 | In 06 |
|---|---|---|---|
| `AccAuditGetandPut` | Customer inline | Yes | Yes |
| `AWSLambdaBasicExecutionRole` | AWS managed | Yes | Yes |
| `PolicyAccountAuditLambdaExecutionRole` | Customer inline | Yes | **Removed** |

The security review removed `PolicyAccountAuditLambdaExecutionRole`. The author identified it as a duplicate of the custom S3 policy. The policy contents are not shown in either screenshot, so the "duplicate" detail is **Not pictured**.

### What the policies grant

- **`AccAuditGetandPut`** (author's description, policy JSON **Not pictured**): `s3:GetObject` on `incoming/*` and `s3:PutObject` on `reports/*`. Access is limited to the two prefixes rather than the whole bucket.
- **`AWSLambdaBasicExecutionRole`**: the AWS-managed policy that lets Lambda create log groups and streams and write log events to CloudWatch.

### Trust relationship

![IAM role trust policy allowing lambda.amazonaws.com to assume the role](screenshots/iam/07-role-trust-relationship.png)
*Screenshot 07: trusted entities. **Pictured.***

The trust policy allows `lambda.amazonaws.com` to perform `sts:AssumeRole`. This is what lets the Lambda service run the function with this role. The screenshot shows `Effect: Allow` with that single service principal and no other principals.

## 8. Technology Stack

- **Python**: audit logic and CSV processing
- **Boto3**: S3 access from Lambda
- **Amazon S3**: input/output storage and event source
- **AWS Lambda**: serverless execution
- **AWS IAM**: execution role, permissions, trust policy
- **Amazon CloudWatch**: Lambda logs (not pictured)
- **JSON**: report format

## 9. Current Limitations

1. **Always returns HTTP 200.** The handler returns `statusCode: 200` even when files fail (Screenshot 04 shows exactly this). Callers must read `errors` and `failed_count` to know whether anything went wrong.
2. **Weak CSV validation.** Missing columns, renamed headers and malformed files are not checked up front.
3. **No status or department validation.** Only `inactive` is flagged. Unknown or swapped values (sample row 8) pass silently.
4. **Case-sensitive duplicate detection.** `SJohnson` and `sjohnson` are treated as different usernames.
5. **Plain-text findings only.** The report has no per-category totals.
6. **Unclassified errors.** Missing objects, permission errors and bad CSVs all appear as raw error strings.
7. **No failure artifact.** A failed file produces no report; the failure appears only in the response and the logs.
8. **No alerting.** There are no metrics or notifications.

## 10. Roadmap

These are plans, **not implemented features**.

- **Phase 1, harden the current tool:** validate headers, status and department values; return a non-200 result or flag when files fail; classify errors; add findings-by-category totals; compare usernames case-insensitively.
- **Phase 2, cloud automation:** notifications for critical findings, scheduled runs, better monitoring, report retention rules.
- **Phase 3, identity integrations:** inactive users, excessive permissions, group-membership reviews, access-review reports. These need additional integrations and security controls.
- **Phase 4, broader IT audit platform:** account lifecycle reviews, access reviews, basic identity governance, configuration audits, compliance reporting.

## 11. Evidence Summary

| Claim | Status | Where |
|---|---|---|
| Bucket with `incoming/` and `reports/` folders | Pictured | 01 |
| `employees.csv` in `incoming/` | Pictured | 02 |
| `employees.json` in `reports/` | Pictured | 03 |
| Test run with one success and one captured failure | Pictured (counts and full error cut off) | 04 |
| Role went from 3 policies to 2 | Pictured | 05, 06 |
| Trust policy for `lambda.amazonaws.com` | Pictured | 07 |
| Audit rules, report format, per-file `try/except` | In source | `src/lambda-function.py` |
| Findings for the nine sample rows | In source (run locally) | `sample-data/employees.csv` |
| `AccAuditGetandPut` grants Get on `incoming/*`, Put on `reports/*` | Not pictured | policy JSON not shown |
| Removed policy was a duplicate | Not pictured | contents not shown |
| S3 event notification with prefix and suffix filter | Not pictured | handler filter is in source |
| Function name `AccountAuditProcessor`, runtime, memory, timeout | Not pictured | none |
| CloudWatch log output | Not pictured | none |
| Upload automatically triggering the function | Not pictured | none |
| `AccessDenied` caused by missing `s3:ListBucket` | Not pictured | message cut off |

## 12. Repository Structure

```text
010-aws-account-audit-tool/
|-- README.md
|-- src/
|   `-- lambda-function.py
|-- sample-data/
|   `-- employees.csv
`-- screenshots/
    |-- s3/
    |   |-- 01-bucket-structure.png
    |   |-- 02-incoming-folder-employees-csv.png
    |   `-- 03-reports-folder-employees-json.png
    |-- lambda/
    |   `-- 04-failure-isolation-test-response.png
    `-- iam/
        |-- 05-role-permissions-before-cleanup.png
        |-- 06-role-permissions-after-cleanup.png
        `-- 07-role-trust-relationship.png
```

## 13. Project Status

**Current version:** initial working implementation.

CSV ingestion, record auditing, JSON report generation, S3 storage and per-file failure isolation work. The next stage is validation, reporting and monitoring improvements before any identity or access integrations.

---

*This is an ongoing learning project. Future capabilities will be documented once they are built and tested.*
