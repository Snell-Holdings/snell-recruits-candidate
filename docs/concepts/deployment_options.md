# Deployment Options

## Free deployment

Local: Deploy for local testing and development.

## Production deployment

There are 4 main options for deploying with the LangGraph Platform:

1. Cloud SaaS

1. Self-Hosted Data Plane

1. Self-Hosted Control Plane

1. Standalone Container

A quick comparison:

|                      | **Cloud SaaS** | **Self-Hosted Data Plane** | **Self-Hosted Control Plane** | **Standalone Container** |
|----------------------|----------------|----------------------------|-------------------------------|--------------------------|
| **Control plane UI/API** | Yes | Yes | Yes | No |
| **CI/CD** | Managed internally by platform | Managed externally by you | Managed externally by you | Managed externally by you |
| **Data/compute residency** | LangChain's cloud | Your cloud | Your cloud | Your cloud |
| **LangSmith compatibility** | Trace to LangSmith SaaS | Trace to LangSmith SaaS | Trace to Self-Hosted LangSmith | Optional tracing |
| **[Pricing](https://www.langchain.com/pricing-langgraph-platform)** | Plus | Enterprise | Enterprise | Enterprise |

## Cloud SaaS

The Cloud SaaS deployment option is a fully managed model for deployment where we manage the control plane and data plane in our cloud. This option provides a simple way to deploy and manage your LangGraph Servers.

Connect your GitHub repositories to the platform and deploy your LangGraph Servers from the control plane UI. The build process (i.e. CI/CD) is managed internally by the platform.

For more information, please see:

* Cloud SaaS Conceptual Guide
* How to deploy to Cloud SaaS

## Self-Hosted Data Plane

**Important**

The Self-Hosted Data Plane deployment option requires an Enterprise plan.

The Self-Hosted Data Plane deployment option is a "hybrid" model for deployment where we manage the control plane in our cloud and you manage the data plane in your cloud. This option provides a way to securely manage your data plane infrastructure, while offloading control plane management to us.

Build a Docker image using the LangGraph CLI and deploy your LangGraph Server from the control plane UI.

Supported Compute Platforms: [Kubernetes](https://kubernetes.io/), [Amazon ECS](https://aws.amazon.com/ecs/) (coming soon!)

For more information, please see:

* Self-Hosted Data Plane Conceptual Guide
* How to deploy the Self-Hosted Data Plane

## Self-Hosted Control Plane

**Important**

The Self-Hosted Control Plane deployment option requires an Enterprise plan.

The Self-Hosted Control Plane deployment option is a fully self-hosted model for deployment where you manage the control plane and data plane in your cloud. This option gives you full control and responsibility of the control plane and data plane infrastructure.

Build a Docker image using the LangGraph CLI and deploy your LangGraph Server from the control plane UI.

Supported Compute Platforms: [Kubernetes](https://kubernetes.io/)

For more information, please see:

* Self-Hosted Control Plane Conceptual Guide
* How to deploy the Self-Hosted Control Plane

## Standalone Container

The Standalone Container deployment option is the least restrictive model for deployment. Deploy standalone instances of a LangGraph Server in your cloud, using any of the available license options.

Build a Docker image using the LangGraph CLI and deploy your LangGraph Server using the container deployment tooling of your choice. Images can be deployed to any compute platform.

For more information, please see:

* Standalone Container Conceptual Guide
* How to deploy a Standalone Container

## Related

For more information, please see:

* LangGraph Platform plans
* [LangGraph Platform pricing](https://www.langchain.com/langgraph-platform-pricing)
