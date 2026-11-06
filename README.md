
# Emerald — Resume Scanner and Job Matcher

## Project Overview
Emerald is a web application that helps job seekers analyze their resumes, identify their skills, and discover suitable career opportunities.

This project is developed as part of the Cloud Computing Work Integrated Project at George Brown College.

## Features
- Upload a resume for analysis
- Extract text from resumes
- Identify professional and technical skills
- Recommend jobs based on detected skills
- Calculate job match percentages
- Display matching and missing skills

## Technologies Used
- Python
- Flask
- HTML and CSS
- Git and GitHub

## Cloud Architecture
The proposed Microsoft Azure architecture includes:
- Azure Front Door
- Canada Central as the primary region
- Canada East as the standby region
- Health checks and priority-based routing for failover

Cloud deployment is planned for a later development stage.

## Project Status
In development. The resume scanning and job matching features are working locally.

## Developer
Michael Zewde

## Academic Project
George Brown College — Cloud Computing
## Azure Multi-Region Architecture

Primary region: West US
Secondary region: Norway East

Both regions passed Azure provider-level
deployment validation on November 6, 2026.

Azure Front Door will be used for health
checks and automatic regional failover.

Deployment status: Not yet deployed.