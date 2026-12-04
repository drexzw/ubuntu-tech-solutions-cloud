# 1. Imports
import boto3
import csv
import io
import json
import os
from urllib.parse import unquote_plus

# 2. Create S3 client
s3 = boto3.client("s3")

# 3. Original employee audit function
def audit_employees(csv_content):
    file = io.StringIO(csv_content)
    reader = csv.DictReader(file)

    count = 0
    usernames = set()
    results = []

    for row in reader:
        findings = []

        username = (row.get("username") or "").strip()
        name = (row.get("name") or "").strip()
        department = (row.get("department") or "").strip()
        status = (row.get("status") or "").strip()

        if not username:
            findings.append("Missing username")
        elif username in usernames:
            findings.append("Duplicate username")
        else:
            usernames.add(username)

        if not name:
            findings.append("Missing name")

        if not department:
            findings.append("Missing department")

        if status.lower() == "inactive":
            findings.append("Inactive account")

        if not findings:
            findings.append("No findings")

        results.append({
            "employee": f"{name}: {username}: {department}: {status}",
            "findings": findings
        })

        count += 1

    return {
        "total_records": count,
        "results": results
    }
    

# 4. Lambda handler
def lambda_handler(event, context):

    errors = []
    successful_files = []

    # Extract bucket and object key
    for record in event["Records"]:
        bucket_name = record["s3"]["bucket"]["name"]
        object_key = record["s3"]["object"]["key"]
        object_key = unquote_plus(object_key)

        if not object_key.startswith("incoming/") or not object_key.lower().endswith(".csv"):
            continue
        
        
        
        

        # Read CSV from S3
        try:
            response = s3.get_object(
                Bucket=bucket_name,
                Key=object_key
            )
            print(f"Successfully downloaded: {object_key}")

            # Decode the csv
            filename = os.path.basename(object_key)
            filename_without_extension = os.path.splitext(filename)[0]
            report_key = f"reports/{filename_without_extension}.json"

            # Run employee audit
            csv_content = response["Body"].read().decode("utf-8")
            audit_results = audit_employees(csv_content)
            print(f"Audit completed: {object_key}")

            # Convert results to JSON
            report = json.dumps(audit_results, indent=4)

            # Upload JSON report to S3
            s3.put_object(
                Bucket=bucket_name,
                Key=report_key,
                Body=report,
                ContentType="application/json"
            )
            print(f"Successfully uploaded: {report_key}")
            
            successful_files.append(object_key)


        except Exception as e:
            errors.append({
                "file": object_key,
                "error": str(e)
            })

            print(f"Error processing {object_key}: {e}")
            continue
            
    successful_count = len(successful_files)
    failed_count = len(errors)
    
    summary = {
        "successful_files": successful_files,
        "errors": errors,
        "successful_count": successful_count,
        "failed_count": failed_count
    }

 # Return response
    return {
        "statusCode": 200,
        "body": json.dumps(summary)
    }
