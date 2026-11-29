# Emerald - Resume Scanner and Job Matcher

## Project Overview

Emerald is a cloud-based resume analysis and job matching
application designed to help job seekers identify their skills,
discover career opportunities, and evaluate job compatibility.

Developed as part of the Cloud Computing Work Integrated
Project at George Brown College.

## Key Features

- PDF and DOCX resume uploads
- Automated resume text extraction
- Technical and professional skill identification
- Job recommendations and match percentages
- Matching and missing skills analysis
- Asynchronous background processing
- Multi-region application deployment
- Automated regional health monitoring
- Failed-job handling and retry mechanisms
- Automated data retention configuration

## Technologies

| Technology | Purpose |
|---|---|
| Python and Flask | Web application |
| Azure App Service | Frontend hosting |
| Azure Functions | Background processing |
| Azure Blob Storage | Resume and result storage |
| Azure Queue Storage | Asynchronous processing |
| Azure SQL Database | Analysis persistence |
| Azure Traffic Manager | DNS-based regional failover |
| Cloudflare Workers | Global HTTPS gateway |
| Managed Identities | Passwordless Azure authentication |
| Bicep | Infrastructure as Code |
| GitHub Actions | CI/CD |
| OpenID Connect | Passwordless deployment authentication |

## Cloud Architecture

- Primary application region: West US
- Secondary application region: Norway East
- Database region: France Central
- Regional storage and processing services
- Priority-based regional routing
- Cloudflare global HTTPS gateway

### Application Workflow

1. The user uploads a PDF or DOCX resume.
2. Flask validates and stores the document in Azure Blob Storage.
3. A processing message is submitted to Azure Queue Storage.
4. Azure Functions extracts text and identifies skills.
5. The job matching engine calculates compatibility scores.
6. Analysis records are saved to Azure SQL Database.
7. Results are stored in Blob Storage.
8. The frontend retrieves and displays the results.

## Security

- HTTPS-only Azure applications
- Managed identity authentication
- Private Blob Storage containers
- Storage shared-key authentication disabled
- Secure HTTP-only session cookies
- File size and signature validation
- HTTP security headers
- Application-scoped deployment permissions
- GitHub OIDC authentication
- Seven-day data retention configuration

## High Availability and Disaster Recovery

Azure Traffic Manager uses priority routing and health checks
to monitor regional application availability.

Regional failover and failback were successfully tested.

Azure SQL geo-replication and planned database failover were
also tested. The secondary database was subsequently removed
to control student subscription costs.

The Cloudflare gateway provides a global HTTPS endpoint.
Its regional reverse proxy and session-aware failover logic
require final integration testing.

## Infrastructure as Code

Bicep templates provide partial infrastructure automation.

- regional.bicep
- storage.bicep
- storage-norway.bicep
- traffic-manager.bicep

The original Azure Front Door design is retained under
infrastructure/archive for historical reference.

The templates do not yet reproduce every deployed resource.

## CI/CD

GitHub Actions workflows provide:

- Python syntax validation
- JavaScript syntax validation
- Bicep compilation
- Azure authentication through OIDC
- Manually triggered application deployment

Deployment is disabled by default to prevent unintended
Azure resource consumption.

Pipeline execution requires final verification.

## Repository Structure

    Emerald/
    |-- app.py
    |-- database.py
    |-- job_matcher.py
    |-- resume_scanner.py
    |-- skills_analyzer.py
    |-- templates/
    |-- azure-functions/
    |-- cloudflare/
    |-- infrastructure/
    |-- .github/workflows/
    |-- requirements.txt
    |-- lifecycle-policy.json
    |-- README.md

## Cost Optimization

- Free-tier Azure App Service plans
- Flex Consumption Azure Functions
- Serverless Azure SQL with automatic pause
- Locally redundant storage
- Storage lifecycle management
- Cloudflare Workers free plan
- Manual deployment controls
- Resource shutdown outside testing periods

## Known Limitations

- Azure Front Door is restricted by the student subscription.
- Active SQL geo-replication was removed for cost control.
- In-progress resume analyses cannot migrate between regions.
- Resume matching uses rule-based analysis rather than AI.
- Scanned image-only resumes may require OCR support.
- File signature validation is not full malware scanning.
- SQL network access requires further hardening.
- Final gateway, retention and CI/CD testing remains pending.

## Project Status

Core application and regional processing have been deployed
and tested successfully.

Final integration, security verification, documentation,
CI/CD execution and demonstration testing are in progress.

## Developer

Michael Zewde

## Academic Project

George Brown College
Cloud Computing - Work Integrated Project
2026

## Final Integration Test Results — November 29, 2026

| Test | Result |
|---|---|
| GitHub CI validation | Passed |
| Passwordless OIDC authentication | Passed |
| CD deployment to all four applications | Passed |
| Global HTTPS gateway | Passed |
| West US resume processing | Passed |
| Automatic failover to Norway East | Passed |
| Backup region resume processing | Passed |
| Automatic failback to West US | Passed |
| PDF and DOCX processing | Passed |
| Unauthorized result access rejection | Passed |
| HTTP security headers | Passed |
| Azure SQL persistence | Passed |
| Duplicate database records | Zero |
| Expired database records | Zero |

### Known Limitations

- SQL geo-replication was removed to conserve Azure student credits.
- In-progress resume analyses cannot migrate between regions.
- Scheduled SQL cleanup execution has not been independently verified.
- Invalid-file rejection and poison-queue handling require further runtime testing.
- Resume analysis uses rule-based matching rather than generative AI.
- Infrastructure as Code covers selected resources, not the entire environment.

