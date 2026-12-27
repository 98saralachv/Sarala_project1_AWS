# Highly Available Multi-VPC Employee Management System on AWS
A fault-tolerant, multi-tier web application deployed on AWS using **VPC Peering**, **Application Load Balancer (ALB)**, and **Auto Scaling Groups**.
## Architecture Diagram
```mermaid
flowchart LR
   User([End User]) -->|HTTP :80| ALB[Application Load Balancer<br/>sarala-app-LB]
   subgraph VPC1 [VPC 1: Application VPC - 12.0.0.0/16]
       ALB -->|Port :5000| ASG[Auto Scaling Group<br/>Min: 1, Desired: 1, Max: 2]
       subgraph AZ1 [ap-southeast-2a]
           EC2_1[Flask App Server<br/>systemd + Python venv]
       end
       subgraph AZ2 [ap-southeast-2b]
           EC2_2[Flask App Server<br/>Auto-Scaled Instance]
       end
       ASG --- EC2_1
       ASG --- EC2_2
   end
   VPC1 <==>|VPC Peering<br/>Custom Route Tables| VPC2
   subgraph VPC2 [VPC 2: Private Database VPC - 10.0.0.0/16]
       subgraph PrivSub [Private Subnets]
           DB[(MySQL / MariaDB<br/>Port :3306)]
       end
   end
   EC2_1 -->|Private IP :3306| DB
   EC2_2 -->|Private IP :3306| DB
```
## Key AWS Architecture & Features
* **Multi-VPC Network Isolation:** Separates public-facing web servers (`VPC 1`) from the private database tier (`VPC 2`).
* **VPC Peering & Custom Routing:** Enables secure, low-latency private IP communication between Flask application instances and the database server without exposing database traffic to the public internet.
* **Application Load Balancer (ALB):** Distributes incoming `HTTP:80` traffic across multiple Availability Zones (`ap-southeast-2a` and `ap-southeast-2b`) to backend Flask servers listening on `Port 5000`.
* **Auto Scaling & Self-Healing:** Uses a custom Golden AMI, Launch Template, ELB health checks, and a Target Tracking CPU scaling policy (`50%` threshold) to automatically replace unhealthy instances and scale during traffic spikes.
* **Zero-Touch Service Management:** Configured a Linux `systemd` service (`flaskapp.service`) inside a Python virtual environment so newly launched EC2 instances boot cleanly into production.
