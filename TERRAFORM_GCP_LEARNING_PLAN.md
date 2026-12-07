# Terraform for GCP - Complete Learning Plan
## From Basics to Advanced

---

## 📚 Course Overview
- **Duration**: 10 weeks (5 days per week)
- **Total Days**: 50 days
- **Difficulty Progression**: Basic → Intermediate → Advanced
- **Repository**: Single repository with organized directory structure
- **Prerequisites**: Basic cloud concepts, CLI familiarity

---

## 🏗️ Repository Structure
```
terraform-gcp-learning/
├── day-01-basics/
├── day-02-basics/
├── ...
├── day-50-advanced/
├── modules/
├── solutions/
├── docs/
├── .github/
└── README.md
```

---

## 📅 Week 1: Foundations (Days 1-5)

### **Day 1: Terraform & GCP Basics**
**Topics Covered:**
- Introduction to Terraform
- Terraform vs other IaC tools
- GCP fundamentals (Projects, Services, Resources)
- Terraform workflow (write, plan, apply, destroy)
- Setting up GCP account and gcloud CLI

**Learning Objectives:**
- Understand what Terraform is and why it's useful
- Grasp basic GCP concepts
- Set up local environment

**Exercise:**
Create your first Terraform configuration to authenticate with GCP.

**Code Files:**
- `day-01-basics/main.tf`
- `day-01-basics/variables.tf`
- `day-01-basics/outputs.tf`
- `day-01-basics/terraform.tfvars.example`
- `day-01-basics/README.md`

**Key Deliverable:**
Successfully authenticate Terraform with GCP project

---

### **Day 2: Variables, Outputs, and Locals**
**Topics Covered:**
- Input variables (types, validation, defaults)
- Output values and their use cases
- Local values
- Variable files and terraform.tfvars
- Variable interpolation and string templates

**Learning Objectives:**
- Create flexible Terraform configurations using variables
- Output useful information from your infrastructure
- Understand variable scope and precedence

**Exercise:**
Create a reusable configuration with parameterized inputs and meaningful outputs.

**Code Files:**
- `day-02-basics/main.tf`
- `day-02-basics/variables.tf`
- `day-02-basics/outputs.tf`
- `day-02-basics/terraform.tfvars`
- `day-02-basics/locals.tf`

**Key Deliverable:**
Understand variable precedence and use all variable types

---

### **Day 3: First GCP Resource - Compute Engine**
**Topics Covered:**
- GCP Compute Engine basics
- Creating GCP resources with Terraform
- Resource blocks and attributes
- Terraform state basics
- Google provider configuration

**Learning Objectives:**
- Create your first GCP VM instance
- Understand resource dependencies
- Learn about state files

**Exercise:**
Create a Compute Engine instance with custom networking.

**Code Files:**
- `day-03-basics/main.tf`
- `day-03-basics/variables.tf`
- `day-03-basics/outputs.tf`
- `day-03-basics/terraform.tfvars`
- `day-03-basics/README.md`

**Key Deliverable:**
SSH into a VM instance created by Terraform

---

### **Day 4: Networking - VPC and Firewall**
**Topics Covered:**
- VPC (Virtual Private Cloud) in GCP
- Subnets and CIDR blocks
- Firewall rules
- Network connectivity
- Security best practices

**Learning Objectives:**
- Design and implement secure networks
- Understand firewall rule implications
- Create production-ready network architecture

**Exercise:**
Build a VPC with multiple subnets and firewall rules.

**Code Files:**
- `day-04-basics/main.tf`
- `day-04-basics/variables.tf`
- `day-04-basics/outputs.tf`
- `day-04-basics/terraform.tfvars`
- `day-04-basics/networking.tf`

**Key Deliverable:**
Create a 3-tier network with proper security rules

---

### **Day 5: Cloud Storage and State Management**
**Topics Covered:**
- Google Cloud Storage (GCS)
- Bucket creation and configuration
- Storage classes and lifecycle policies
- Remote state management
- State locking with GCS backend

**Learning Objectives:**
- Manage cloud storage with Terraform
- Set up remote state backend
- Understand state security

**Exercise:**
Create GCS buckets and configure Terraform remote state backend.

**Code Files:**
- `day-05-basics/main.tf`
- `day-05-basics/variables.tf`
- `day-05-basics/outputs.tf`
- `day-05-basics/backend.tf`
- `day-05-basics/terraform.tfvars`

**Key Deliverable:**
Remote state configured and working

---

## 📅 Week 2: Core Concepts (Days 6-10)

### **Day 6: Terraform Modules - Introduction**
**Topics Covered:**
- What are modules and why use them
- Module structure
- Module inputs and outputs
- Local vs registry modules
- Module versioning

**Learning Objectives:**
- Understand module benefits
- Create your first reusable module
- Use modules from Terraform registry

**Exercise:**
Create a reusable VM module that can be called multiple times.

**Code Files:**
- `modules/compute_instance/main.tf`
- `modules/compute_instance/variables.tf`
- `modules/compute_instance/outputs.tf`
- `day-06-core/main.tf`
- `day-06-core/terraform.tfvars`

**Key Deliverable:**
Modularized compute instance creation

---

### **Day 7: Advanced Modules - Networking Module**
**Topics Covered:**
- Complex module design
- Module composition
- Module dependencies
- Testing modules
- Module documentation

**Learning Objectives:**
- Create sophisticated, reusable modules
- Design module interfaces properly
- Document module usage

**Exercise:**
Create a comprehensive networking module for VPC setup.

**Code Files:**
- `modules/networking/main.tf`
- `modules/networking/variables.tf`
- `modules/networking/outputs.tf`
- `modules/networking/README.md`
- `day-07-core/main.tf`

**Key Deliverable:**
Complete networking module with documentation

---

### **Day 8: Data Sources and Conditionals**
**Topics Covered:**
- Data sources in Terraform
- Dynamic blocks
- Conditionals (count, for_each)
- Conditional expressions
- Complex logic in Terraform

**Learning Objectives:**
- Query existing GCP resources
- Use dynamic configuration
- Implement conditional resource creation

**Exercise:**
Create infrastructure that adapts based on environment variables.

**Code Files:**
- `day-08-core/main.tf`
- `day-08-core/variables.tf`
- `day-08-core/data.tf`
- `day-08-core/terraform.tfvars`

**Key Deliverable:**
Dynamic infrastructure using count and for_each

---

### **Day 9: Cloud SQL and Databases**
**Topics Covered:**
- Google Cloud SQL basics
- Database instances and backups
- Database users and permissions
- Private IP connectivity
- Database security

**Learning Objectives:**
- Deploy and manage databases with Terraform
- Configure secure database access
- Manage database users

**Exercise:**
Create a Cloud SQL PostgreSQL instance with proper backups and security.

**Code Files:**
- `day-09-core/main.tf`
- `day-09-core/variables.tf`
- `day-09-core/outputs.tf`
- `day-09-core/terraform.tfvars`

**Key Deliverable:**
Fully functional Cloud SQL instance with Terraform

---

### **Day 10: Cloud Run and Serverless**
**Topics Covered:**
- Google Cloud Run basics
- Container deployment
- Service configuration
- Identity and Access Management (IAM)
- Serverless networking

**Learning Objectives:**
- Deploy containerized applications
- Manage Cloud Run services
- Understand serverless architecture

**Exercise:**
Deploy a simple containerized application to Cloud Run.

**Code Files:**
- `day-10-core/main.tf`
- `day-10-core/variables.tf`
- `day-10-core/outputs.tf`
- `day-10-core/terraform.tfvars`
- `day-10-core/Dockerfile`

**Key Deliverable:**
Cloud Run service deployed via Terraform

---

## 📅 Week 3: Intermediate Topics (Days 11-15)

### **Day 11: GKE - Kubernetes Cluster Basics**
**Topics Covered:**
- Google Kubernetes Engine (GKE) overview
- Cluster creation and configuration
- Node pools and scaling
- Kubernetes networking
- GKE security

**Learning Objectives:**
- Deploy a Kubernetes cluster
- Configure node pools
- Understand GKE architecture

**Exercise:**
Create a GKE cluster with multiple node pools.

**Code Files:**
- `day-11-intermediate/main.tf`
- `day-11-intermediate/variables.tf`
- `day-11-intermediate/outputs.tf`
- `day-11-intermediate/gke.tf`
- `day-11-intermediate/terraform.tfvars`

**Key Deliverable:**
Running GKE cluster with Terraform

---

### **Day 12: Kubernetes Workloads with Terraform**
**Topics Covered:**
- Kubernetes provider for Terraform
- Deploying workloads (Pods, Deployments)
- Services and ingress
- ConfigMaps and Secrets
- Helm integration

**Learning Objectives:**
- Deploy applications to Kubernetes
- Manage Kubernetes resources via Terraform
- Integrate Helm charts

**Exercise:**
Deploy a multi-tier application to GKE.

**Code Files:**
- `day-12-intermediate/main.tf`
- `day-12-intermediate/kubernetes_deployments.tf`
- `day-12-intermediate/kubernetes_services.tf`
- `day-12-intermediate/variables.tf`
- `day-12-intermediate/terraform.tfvars`

**Key Deliverable:**
Full application stack running on GKE

---

### **Day 13: IAM and Security**
**Topics Covered:**
- GCP IAM concepts (Roles, Members, Permissions)
- Service accounts
- Terraform IAM resources
- Best practices for security
- Audit logging

**Learning Objectives:**
- Implement least privilege access
- Create and manage service accounts
- Audit infrastructure changes

**Exercise:**
Create a secure multi-environment setup with proper IAM roles.

**Code Files:**
- `day-13-intermediate/main.tf`
- `day-13-intermediate/iam.tf`
- `day-13-intermediate/service_accounts.tf`
- `day-13-intermediate/variables.tf`
- `day-13-intermediate/terraform.tfvars`

**Key Deliverable:**
Secure IAM configuration following best practices

---

### **Day 14: Monitoring and Logging**
**Topics Covered:**
- Google Cloud Monitoring basics
- Cloud Logging setup
- Creating alerts
- Custom metrics
- Terraform monitoring resources

**Learning Objectives:**
- Set up comprehensive monitoring
- Create meaningful alerts
- Configure logging

**Exercise:**
Create monitoring and alerting for your infrastructure.

**Code Files:**
- `day-14-intermediate/main.tf`
- `day-14-intermediate/monitoring.tf`
- `day-14-intermediate/alerting_policies.tf`
- `day-14-intermediate/variables.tf`
- `day-14-intermediate/terraform.tfvars`

**Key Deliverable:**
Complete monitoring and alerting setup

---

### **Day 15: Workspaces and Environment Management**
**Topics Covered:**
- Terraform workspaces
- Managing multiple environments
- Workspace naming conventions
- Environment-specific variables
- Best practices for environments

**Learning Objectives:**
- Manage dev, staging, and production environments
- Use workspaces effectively
- Avoid environment conflicts

**Exercise:**
Create a structure supporting dev, staging, and production.

**Code Files:**
- `day-15-intermediate/terraform.tfvars.dev`
- `day-15-intermediate/terraform.tfvars.staging`
- `day-15-intermediate/terraform.tfvars.prod`
- `day-15-intermediate/main.tf`
- `day-15-intermediate/variables.tf`

**Key Deliverable:**
Multi-environment Terraform setup

---

## 📅 Week 4: Advanced Topics (Days 16-20)

### **Day 16: Testing Infrastructure with Terraform**
**Topics Covered:**
- Terraform validation and format
- Policy as Code (Sentinel/OPA)
- Terraform testing tools
- Unit and integration tests
- CI/CD validation

**Learning Objectives:**
- Validate Terraform configurations
- Implement policy enforcement
- Test infrastructure changes

**Exercise:**
Set up pre-commit hooks and policy validation.

**Code Files:**
- `day-16-advanced/.pre-commit-config.yaml`
- `day-16-advanced/terraform.tf`
- `day-16-advanced/main.tf`
- `day-16-advanced/terraform_validation.sh`

**Key Deliverable:**
Automated validation pipeline

---

### **Day 17: CI/CD with Terraform and GitHub Actions**
**Topics Covered:**
- GitHub Actions basics for Terraform
- Terraform Plan and Apply workflows
- Automated deployments
- Pull request workflows
- Deployment approvals

**Learning Objectives:**
- Automate Terraform deployments
- Review infrastructure changes in PR
- Implement approval gates

**Exercise:**
Create a GitHub Actions workflow for Terraform.

**Code Files:**
- `.github/workflows/terraform-plan.yml`
- `.github/workflows/terraform-apply.yml`
- `day-17-advanced/main.tf`
- `day-17-advanced/README.md`

**Key Deliverable:**
Automated Terraform CI/CD pipeline

---

### **Day 18: Advanced State Management**
**Topics Covered:**
- State file structure
- State locking and consistency
- State import and export
- Migrating state between backends
- Disaster recovery

**Learning Objectives:**
- Manage state safely at scale
- Handle state migrations
- Recover from state issues

**Exercise:**
Migrate state from local to GCS backend.

**Code Files:**
- `day-18-advanced/migration/main.tf`
- `day-18-advanced/migration/backend.tf`
- `day-18-advanced/migration/migration_guide.md`

**Key Deliverable:**
Successful state migration with zero downtime

---

### **Day 19: Custom Providers and Plugins**
**Topics Covered:**
- Terraform provider development basics
- Creating custom providers
- Plugin architecture
- Testing custom providers
- Publishing to Terraform Registry

**Learning Objectives:**
- Understand provider extensibility
- Build basic provider
- Integrate with Terraform

**Exercise:**
Create a simple custom provider (or extend existing one).

**Code Files:**
- `day-19-advanced/custom_provider/main.go`
- `day-19-advanced/custom_provider/resource.go`
- `day-19-advanced/custom_provider/main.tf`
- `day-19-advanced/custom_provider/README.md`

**Key Deliverable:**
Functional custom provider

---

### **Day 20: Scaling and Performance**
**Topics Covered:**
- Terraform performance optimization
- Handling large state files
- Parallelism and resource dependencies
- Module refactoring for scale
- Enterprise Terraform setup

**Learning Objectives:**
- Optimize Terraform for large infrastructure
- Handle complex dependencies
- Scale operations

**Exercise:**
Refactor large configuration for better performance.

**Code Files:**
- `day-20-advanced/performance/main.tf`
- `day-20-advanced/performance/optimization_tips.md`

**Key Deliverable:**
Optimized Terraform configuration

---

## 📅 Week 5: Real-World Projects (Days 21-25)

### **Day 21: Project 1 - Multi-Tier Web Application (Part 1)**
**Topics Covered:**
- Application architecture design
- Infrastructure planning
- Terraform project structure
- Module composition

**Learning Objectives:**
- Design scalable application infrastructure
- Plan Terraform structure
- Create foundational modules

**Code Files:**
- `projects/web-app-multi-tier/phase1/main.tf`
- `projects/web-app-multi-tier/phase1/networking.tf`
- `projects/web-app-multi-tier/phase1/compute.tf`

**Key Deliverable:**
Complete infrastructure design and modules

---

### **Day 22: Project 1 - Multi-Tier Web Application (Part 2)**
**Topics Covered:**
- Database integration
- Load balancing
- Auto-scaling
- Security hardening

**Learning Objectives:**
- Implement load balancing
- Configure auto-scaling
- Secure application tier

**Code Files:**
- `projects/web-app-multi-tier/phase2/database.tf`
- `projects/web-app-multi-tier/phase2/loadbalancer.tf`
- `projects/web-app-multi-tier/phase2/autoscaling.tf`

**Key Deliverable:**
Fully functional multi-tier application

---

### **Day 23: Project 1 - Monitoring and Deployment**
**Topics Covered:**
- Application monitoring
- Log aggregation
- Deployment pipeline
- Health checks

**Learning Objectives:**
- Comprehensive infrastructure observability
- Automated deployments
- Production readiness

**Code Files:**
- `projects/web-app-multi-tier/phase3/monitoring.tf`
- `projects/web-app-multi-tier/phase3/logging.tf`
- `projects/web-app-multi-tier/phase3/outputs.tf`

**Key Deliverable:**
Production-ready application infrastructure

---

### **Day 24: Project 2 - Microservices on GKE (Part 1)**
**Topics Covered:**
- Microservices architecture
- GKE cluster design
- Service mesh basics
- Container registry

**Learning Objectives:**
- Design microservices infrastructure
- Set up GKE for production
- Manage containers

**Code Files:**
- `projects/microservices-gke/phase1/gke.tf`
- `projects/microservices-gke/phase1/container_registry.tf`
- `projects/microservices-gke/phase1/networking.tf`

**Key Deliverable:**
GKE cluster ready for microservices

---

### **Day 25: Project 2 - Microservices Deployment**
**Topics Covered:**
- Service deployment
- Cross-service networking
- API management
- Security policies

**Learning Objectives:**
- Deploy complete microservices architecture
- Implement service-to-service communication
- Secure APIs

**Code Files:**
- `projects/microservices-gke/phase2/services.tf`
- `projects/microservices-gke/phase2/networking_policies.tf`
- `projects/microservices-gke/phase2/api_gateway.tf`

**Key Deliverable:**
Complete microservices architecture on GKE

---

## 📅 Weeks 6-10: Specialized Topics (Days 26-50)

### **Days 26-30: Big Data & Analytics**
- Cloud Dataflow
- BigQuery
- Cloud Pub/Sub
- Data pipelines
- Real-time analytics

### **Days 31-35: Machine Learning Infrastructure**
- Vertex AI setup
- Training pipelines
- Model deployment
- Experiment tracking
- MLOps with Terraform

### **Days 36-40: Security & Compliance**
- Security best practices
- Compliance (GDPR, SOC2, PCI)
- VPC Service Controls
- Secret management
- Encryption

### **Days 41-45: Disaster Recovery & Backup**
- Multi-region setup
- Backup strategies
- Failover mechanisms
- Disaster recovery testing
- Business continuity

### **Days 46-50: Capstone & Advanced Optimization**
- Complete real-world project
- Performance tuning
- Cost optimization
- Production hardening
- Enterprise patterns

---

## 🛠️ Common Modules Used Across All Days

```
modules/
├── compute_instance/
├── networking/
├── database/
├── kubernetes/
├── load_balancer/
├── monitoring/
├── iam/
├── storage/
└── shared/
```

---

## 📋 Getting Started

### Prerequisites
- GCP account with billing enabled
- `gcloud` CLI installed and configured
- Terraform 1.0+ installed
- Text editor or IDE (VS Code recommended)
- Git for version control

### Setup Steps
1. Clone the repository
2. Configure GCP credentials: `gcloud auth application-default login`
3. Set your GCP project: `gcloud config set project YOUR_PROJECT_ID`
4. For each day, navigate to the directory and follow README.md

### Best Practices
- Always run `terraform plan` before `terraform apply`
- Use meaningful variable names
- Document your configurations
- Test in a dev environment first
- Use remote state for team projects
- Enable cost monitoring

---

## 📚 Learning Resources

### Official Documentation
- [Terraform Documentation](https://www.terraform.io/docs)
- [Google Cloud Platform Documentation](https://cloud.google.com/docs)
- [Terraform GCP Provider](https://registry.terraform.io/providers/hashicorp/google/latest)

### Community Resources
- Terraform Slack Community
- Stack Overflow (terraform tag)
- GitHub Discussions

---

## ✅ Assessment Criteria

For each day:
- [ ] Code runs without errors
- [ ] All resources created successfully
- [ ] Outputs display correctly
- [ ] Can destroy and recreate infrastructure
- [ ] Documentation is clear
- [ ] Code follows Terraform style guide

---

## 🎯 Next Steps After Course

1. Build your own project using learned concepts
2. Contribute to open-source Terraform modules
3. Pursue Terraform Associate certification
4. Explore advanced provider development
5. Join Terraform community initiatives

---

**Happy Learning! 🚀**
