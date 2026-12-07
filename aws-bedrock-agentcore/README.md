# SupportDesk Multi-Agent System — Amazon Bedrock + AgentCore

Deployable reference implementation using Claude Sonnet 4 on Amazon Bedrock, Strands Agents, AgentCore Runtime, an IAM-authenticated AgentCore Gateway with two Lambda tools, AgentCore Memory, and CloudWatch observability.

**Deployment status:** the code and infrastructure are committed; no AWS account credentials or AWS deployment access are available in this session, so cloud resources have not been provisioned. Follow the steps below to deploy in your AWS account.

## Architecture

~~~mermaid
flowchart TD
 U[Employee / API client] --> R[AgentCore Runtime]
 R --> O[Strands orchestrator]
 O --> IT[IT specialist]
 O --> HR[HR policy specialist]
 O --> AC[Account specialist]
 IT --> G[AgentCore Gateway - IAM / MCP]
 HR --> G
 AC --> G
 G --> L[Lambda enterprise tools]
 L --> D1[(Customer DynamoDB)]
 L --> D2[(Knowledge DynamoDB)]
 R <--> M[AgentCore Memory]
 R --> CW[CloudWatch logs and traces]
~~~

- Orchestrator: intent routing and synthesis.
- IT specialist: device, network, software and incident support.
- HR specialist: policy and employee-process questions.
- Account specialist: customer/account record context.
- Gateway tools: lookup_customer_record and search_support_knowledge. Both are read-only demo integrations.

## Security boundaries

- Gateway inbound authorization is AWS IAM (SigV4), not an unauthenticated MCP endpoint.
- AgentCore CLI wires the Runtime role to Gateway; Gateway invokes Lambda using its service role.
- Lambda has least-privilege read-only access to two DynamoDB tables and returns allowlisted fields.
- No mutation tools are exposed. Add a separate human approval workflow and executor for writes.
- Runtime session IDs scope AgentCore Memory. The sample accepts actor_id in the payload for demonstration only; production must derive identity from verified JWT/IAM claims, never caller-supplied data.

## Prerequisites

AWS account with permissions for AgentCore Runtime/Gateway/Memory, Bedrock model invocation, Lambda, IAM, DynamoDB and CloudWatch; AWS CLI v2; SAM CLI; Node.js 20+; Python 3.11+; current AgentCore CLI. Configure an AWS profile or assumed IAM role. Never commit credentials.

## Region and model

- Default AWS region: us-west-2 (override with AWS_REGION).
- Bedrock model: us.anthropic.claude-sonnet-4-20250514-v1:0 (US cross-region inference profile). Confirm model access and regional availability in your account.

## Deploy

1. Install current AgentCore CLI (the older starter toolkit is deprecated):

   ~~~bash
   npm install -g @aws/agentcore
   aws sts get-caller-identity
   ~~~

2. Deploy Lambda tools and DynamoDB tables:

   ~~~bash
   cd aws-bedrock-agentcore
   sam build --template-file infra/template.yaml
   sam deploy --template-file infra/template.yaml --stack-name supportdesk-agent-tools --capabilities CAPABILITY_IAM --resolve-s3 --region us-west-2
   ~~~

   Copy the ToolsFunctionArn output. Optionally seed safe sample data after installing boto3 locally: `pip install boto3` then `python scripts/seed_demo_data.py` from this folder.

3. In a clean working directory, scaffold an AgentCore Strands project:

   ~~~bash
   mkdir ../supportdesk-agentcore-deploy
   cd ../supportdesk-agentcore-deploy
   agentcore create --name SupportDeskAgents --template agent-python-strands
   ~~~

   Copy this repository's runtime/main.py to the generated project at app/agent/main.py. From the generated project root, install the extra runtime packages with: uv add bedrock-agentcore strands-agents mcp mcp-proxy-for-aws boto3. Keep the generated app/agent/pyproject.toml and AgentCore project metadata; do not replace them wholesale. Keep generated account-specific AgentCore project configuration local and uncommitted.

4. In the generated project directory, create the IAM-protected Gateway and target:

   ~~~bash
   agentcore add gateway --name tools --protocol-type MCP --authorizer-type AWS_IAM
   ~~~

   Copy this repository's schemas/tools.json into the generated project root as tools.json. Then substitute the Lambda ARN from step 2:

   ~~~bash
   agentcore add gateway-target --gateway tools --target-configuration '{"name":"SupportDeskTools","targetType":"lambdaFunctionArn","lambdaFunctionArn":{"lambdaArn":"<TOOLS_FUNCTION_ARN>","toolSchemaFile":"tools.json"}}'
   agentcore add memory --name agentMemory --strategies SUMMARIZATION
   agentcore deploy
   ~~~

   Review generated IAM permissions before deployment. CLI creates the Gateway service role, target, memory and Runtime resources.

5. Check deployment and invoke (use the runtime name reported by status):

   ~~~bash
   agentcore status --json
   agentcore invoke --runtime agent --payload '{"prompt":"Find the password reset steps for an employee","session_id":"demo-session-001","actor_id":"demo-employee"}'
   ~~~

   Inspect AgentCore GenAI Observability and CloudWatch logs for the invocation trace and structured log events. Enable CloudWatch Transaction Search once per account/region.

## Dependencies and configuration

Python dependencies are in requirements.txt. Environment variables: AWS_REGION, BEDROCK_MODEL_ID, AGENTCORE_GATEWAY_TOOLS_URL, MEMORY_AGENTMEMORY_ID, CUSTOMER_TABLE, KNOWLEDGE_TABLE. AgentCore CLI injects/configures the Gateway and Memory resource settings when they are declared in the project.

## Repository layout

- runtime/main.py — Strands multi-agent runtime, IAM-signed MCP client, AgentCore Memory, structured logs.
- lambda/tools.py — two read-only enterprise tools.
- schemas/tools.json — Gateway MCP tool schemas.
- infra/template.yaml — SAM/CloudFormation for Lambda and DynamoDB.
- docs/ARCHITECTURE.md — design and production hardening notes.
- scripts/seed_demo_data.py — seeds non-sensitive demo customer and knowledge records.
- requirements.txt — Python dependency list.

## Production hardening

Integrate enterprise OIDC/JWT identity and derive actor identity from verified claims; replace demo tables with authorized enterprise APIs; enforce tenant/record-level authorization; add PII redaction, prompt-injection tests, tool allowlists, KMS/VPC/retention controls, alarms and SLOs. Implement human approval plus an idempotent executor before adding any write tools. The sample knowledge scan is demo-scale; use Bedrock Knowledge Bases or OpenSearch for production retrieval.


## Enterprise architecture and governance deliverables

- [Architecture decision record: model, region, IAM, VPC, residency and cost controls](docs/ADR-001-enterprise-deployment.md)
- [AgentCore Gateway Cedar policy matrix and three policy templates](docs/policies/README.md)
- [Incident response, investigation and rollback runbook](docs/INCIDENT_RUNBOOK.md)
- [Evaluation plan, cadence and release pass/fail gates](docs/EVALUATION_PLAN.md)
- [Detailed architecture and operating model](docs/ARCHITECTURE.md)

The Cedar examples are templates: replace the example role/Gateway identifiers and validate action names against the deployed Gateway schema. The sample runtime currently uses a single Runtime role and caller-supplied actor_id for demonstration; the ADR and policy matrix document the required production identity and role-separation work. Do not treat the sample as production-ready until those gaps and the listed acceptance gates are closed.

## AWS references

- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-cli-get-started.html
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-create.html
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-add-target-lambda.html
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-get-started.html
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability-get-started.html
