@'
# Emerald - Resume Scanner and Job Matcher

## Project Overview

Emerald is a multi-region cloud-based resume analysis and job matching application designed to help job seekers identify their skills, discover career opportunities, and evaluate job compatibility.

The project demonstrates practical cloud engineering through distributed architecture, asynchronous processing, secure resource integration, infrastructure automation, CI/CD, and regional failover.

Developed as part of the Cloud Computing Work Integrated Project at George Brown College, 2026.

## Technical Documentation

[View the Professional Engineering Portfolio (PDF)](./Emerald-Professional-Engineering-Portfolio.pdf)

The report provides comprehensive documentation of the final architecture, resource configurations, implementation, security, deployment pipelines, integration testing, engineering decisions, cost optimization, and architectural limitations.

## Key Features

- PDF and DOCX resume uploads
- Automated resume text extraction
- Technical and professional skill identification
- Job recommendations and compatibility scores
- Matching and missing skills analysis
- Asynchronous background processing
- Multi-region application deployment
- Automated regional health monitoring
- Regional failover and failback
- Global HTTPS application gateway
- Failed-job handling and retry mechanisms
- Automated data retention configuration
- Passwordless Azure resource authentication
- Automated CI/CD workflows

## Technology Stack

| Technology | Purpose |
|---|---|
| Python and Flask | Web application |
| Azure App Service | Regional frontend hosting |
| Azure Functions | Event-driven background processing |
| Azure Blob Storage | Resume and result storage |
| Azure Queue Storage | Asynchronous message processing |
| Azure SQL Database | Persistent analysis records |
| Azure Traffic Manager | DNS-based regional failover |
| Cloudflare Workers | Global HTTPS reverse proxy |
| Azure Managed Identities | Passwordless authentication |
| Microsoft Entra ID | Identity and access management |
| Azure RBAC | Resource-level access control |
| Azure Application Insights | Application monitoring |
| Bicep | Infrastructure as Code |
| GitHub Actions | CI/CD |
| OpenID Connect | Passwordless deployment authentication |

## Cloud Architecture

### Regional Deployment

| Region | Role |
|---|---|
| West US | Primary application and processing region |
| Norway East | Secondary application and processing region |
| France Central | Active Azure SQL Database region |

The architecture consists of regional web applications, storage accounts, queue-based processing services, and a shared active SQL database.

Azure Traffic Manager provides DNS-based priority routing, while Cloudflare Workers provides the global HTTPS gateway with application-level regional routing.

The complete architecture diagram is included in the professional engineering portfolio.

## Application Workflow

1. The user uploads a PDF or DOCX resume.
2. Flask validates the file type, signature, and size.
3. The resume is stored in Azure Blob Storage.
4. A processing message is submitted to Azure Queue Storage.
5. A queue-triggered Azure Function processes the resume.
6. Resume text is extracted and relevant skills are identified.
7. The rule-based matching engine calculates compatibility scores.
8. Analysis records are persisted in Azure SQL Database.
9. Processing results are stored in Blob Storage.
10. The frontend retrieves and displays results to the authorized user.

## Security Architecture

- HTTPS-only Azure applications
- System-assigned and user-assigned managed identities
- Microsoft Entra authentication for Azure SQL
- Azure role-based access control
- Private Blob Storage containers
- Disabled storage shared-key authentication
- Resource-scoped deployment permissions
- SQL object-level read permissions for the frontend
- Secure HTTP-only session cookies
- Session-based result access authorization
- File size, extension, and signature validation
- HTTP security headers
- GitHub OIDC authentication
- Seven-day data retention configuration

These controls reduce reliance on stored credentials and help protect application resources and user data.

## High Availability and Disaster Recovery

### Azure Traffic Manager

- Priority-based endpoint routing
- HTTPS health monitoring
- Primary and secondary regional endpoints
- Automatic DNS-based failover and failback

### Cloudflare Global Gateway

- Global HTTPS entry point
- Regional reverse proxy routing
- Primary-region preference
- Secondary-region failover
- Session-aware regional result routing

Regional failover and failback were successfully tested during final integration testing.

### Database Disaster Recovery

Azure SQL geo-replication and planned database failover were implemented and tested during development.

The secondary database was subsequently removed to conserve Azure student credits.

The final deployed architecture uses a single active database in France Central and does not provide active database-level geographic redundancy.

## Infrastructure as Code

Azure Bicep templates automate selected infrastructure deployments.

- regional.bicep
- storage.bicep
- storage-norway.bicep
- traffic-manager.bicep

The original Azure Front Door architecture is retained under infrastructure/archive/ for historical reference.

The templates cover selected infrastructure components and do not yet reproduce the entire deployed environment.

## Continuous Integration and Deployment

### Continuous Integration

- Python syntax validation
- JavaScript syntax validation
- Bicep compilation
- Automated validation following repository changes

### Continuous Deployment

- Manually triggered deployment workflow
- Passwordless Azure authentication through OIDC
- Deployment to both regional web applications
- Deployment to both regional Function Apps
- Resource-scoped deployment permissions

CI validation, OIDC authentication, and deployment to all four applications were successfully verified during final integration testing.

Manual deployment controls help prevent unintended Azure resource consumption.

## Monitoring and Reliability

- Azure Traffic Manager endpoint health monitoring
- Azure Application Insights monitoring
- Azure Functions execution monitoring
- Cloudflare Worker logging
- GitHub Actions workflow execution logs
- Queue-based asynchronous processing
- Failed-job handling and retry mechanisms
- Storage lifecycle management

## Final Integration Test Results

Testing completed on November 29, 2026.

| Test | Result |
|---|---|
| GitHub CI validation | Passed |
| Passwordless OIDC authentication | Passed |
| CD deployment to all four applications | Passed |
| Global HTTPS gateway | Passed |
| West US resume processing | Passed |
| Automatic failover to Norway East | Passed |
| Secondary-region resume processing | Passed |
| Automatic failback to West US | Passed |
| PDF and DOCX processing | Passed |
| Unauthorized result access rejection | Passed |
| HTTP security headers | Passed |
| Azure SQL persistence | Passed |
| Duplicate database records | Zero observed |
| Expired database records | Zero observed |

These results represent the project's recorded final integration tests and do not constitute a production security audit or formal availability guarantee.

## Repository Structure

    Emerald/
    |-- .github/
    |   |-- workflows/
    |       |-- ci.yml
    |       |-- cd.yml
    |-- azure-functions/
    |-- cloudflare/
    |   |-- worker.js
    |-- infrastructure/
    |   |-- archive/
    |-- templates/
    |-- app.py
    |-- database.py
    |-- job_matcher.py
    |-- resume_scanner.py
    |-- skills_analyzer.py
    |-- save_analysis.py
    |-- setup_database.py
    |-- grant_select.sql
    |-- regional.bicep
    |-- storage.bicep
    |-- storage-norway.bicep
    |-- traffic-manager.bicep
    |-- lifecycle-policy.json
    |-- requirements.txt
    |-- Emerald-Professional-Engineering-Portfolio.pdf
    |-- README.md

## Cost Optimization

The infrastructure was designed within the constraints of an Azure student subscription.

- Free-tier Azure App Service plans
- Azure Functions Flex Consumption hosting
- Serverless Azure SQL Database
- Automatic SQL database pause
- Locally redundant storage
- Storage lifecycle management
- Cloudflare Workers free plan
- Manual deployment controls
- Removal of unnecessary database replication
- Resource lifecycle and cleanup planning

## Engineering Challenges and Decisions

### Azure Subscription Restrictions

The original architecture proposed Azure Front Door and Canadian deployment regions.

Subscription and service availability restrictions required adjustments to the final architecture.

Azure Traffic Manager and Cloudflare Workers were selected to provide regional routing and a global HTTPS gateway.

### Secure Authentication

Managed identities and GitHub OIDC were implemented to reduce dependence on stored credentials and deployment secrets.

### Asynchronous Processing

Azure Queue Storage and Azure Functions were used to separate resume processing from frontend requests.

This design reduces dependency on long-running synchronous web requests and supports independent background processing.

### Database Redundancy Trade-off

SQL geo-replication was tested but removed from the final deployment to balance availability requirements against student subscription costs.

## Known Limitations

- Active SQL geo-replication is not included in the final deployment.
- The active SQL database remains a shared regional dependency.
- In-progress resume analyses cannot automatically migrate between regions.
- Resume matching uses rule-based analysis rather than generative AI.
- Scanned image-only resumes may require OCR support.
- File signature validation does not provide full malware scanning.
- SQL network access requires further hardening.
- Scheduled SQL cleanup execution has not been independently verified.
- Invalid-file rejection and poison-queue handling require additional runtime testing.
- Infrastructure as Code does not cover every deployed resource.
- Production-scale performance and load testing remain outside the verified project scope.

## Future Improvements

- Restore database-level geographic redundancy.
- Implement complete infrastructure deployment automation.
- Introduce private endpoints and stronger network isolation.
- Improve malware scanning and document validation.
- Implement OCR for scanned resumes.
- Expand automated unit and integration testing.
- Improve poison-queue monitoring and recovery.
- Introduce centralized observability and alerting.
- Implement cross-region processing state recovery.
- Evaluate AI-assisted semantic job matching.
- Conduct production-scale load and resilience testing.

## Engineering Skills Demonstrated

- Cloud solution architecture
- Multi-region infrastructure deployment
- Azure resource provisioning
- Serverless application development
- Event-driven architecture
- Distributed application integration
- Infrastructure as Code
- Identity and access management
- Cloud security implementation
- CI/CD pipeline development
- Passwordless authentication
- High availability and disaster recovery
- Application monitoring
- Technical troubleshooting
- Cloud cost optimization
- Technical documentation

## Project Status

| Milestone | Status |
|---|---|
| Application implementation | Completed |
| Multi-region deployment | Completed |
| CI/CD verification | Completed |
| Regional failover and failback testing | Completed |
| Final integration testing | Completed within documented scope |
| Technical documentation | Completed |
| Academic demonstration and submission | Completed |

Emerald is an academic cloud engineering proof of concept demonstrating practical implementation of a distributed, multi-region Azure application.

The project is not represented as a production-ready commercial service.

## Developer

Michael Zewde

Cloud Computing | Azure | Cloud Engineering | DevOps

## Academic Project

George Brown College

Cloud Computing - Work Integrated Project

2026
'@ | Set-Content -Path README.md -Encoding UTF8