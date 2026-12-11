
# Ubuntu Tech Solutions Company Structure

Ubuntu Tech Solutions is a fictional managed IT services company created for this portfolio.

## Organization Chart

```mermaid
flowchart TB
    CEO["Chief Executive Officer"]

    CEO --> IT["IT Manager"]
    CEO --> DEV["Development Department"]
    CEO --> FIN["Finance Department"]

    IT --> CLOUD["Cloud Administrator"]
    IT --> HD["Help Desk Team"]
    IT --> SYS["Systems Administrator"]

    DEV --> ENG["Software Engineers"]
    DEV --> QA["QA Engineers"]

    FIN --> FM["Finance Manager"]
```

## Department Responsibilities

| Department | Roles | Primary responsibility |
|---|---|---|
| Executive | CEO | Company leadership and strategic decisions |
| Information Technology | IT Manager, Cloud Administrator, Help Desk Team, Systems Administrator | IT support, infrastructure, cloud operations and security |
| Development | Software Engineers, QA Engineers | Software development and quality assurance |
| Finance | Finance Manager | Financial planning, accounting and financial operations |

## Relationship to the AWS Projects

The Information Technology Department's roles provide the business context for the IAM groups and access controls demonstrated in projects 001 and 009.

The organization chart represents the fictional company's proposed structure. It does not claim that every role or department was separately implemented in AWS.
