# Architecture and operating model

## Request path

1. AgentCore Runtime receives the invocation in a session-isolated environment.
2. A Strands orchestrator uses Claude Sonnet 4 on Amazon Bedrock to delegate to a focused specialist.
3. IT, HR and account specialists use an IAM SigV4-signed MCP client to discover and call Gateway tools.
4. AgentCore Gateway authorizes the Runtime IAM principal and invokes the Lambda target using its Gateway service role.
5. Lambda validates arguments and reads approved fields from DynamoDB.
6. The orchestrator synthesizes evidence and stores the conversation turn in AgentCore Memory, scoped by actor and session.
7. Runtime instrumentation and structured logs provide trace and request correlation in CloudWatch.

## Agent responsibilities

| Agent | Responsibility | Tools |
|---|---|---|
| Orchestrator | Intent routing and synthesis | Specialist delegation |
| IT specialist | Devices, networks, software, incidents | Knowledge search |
| HR specialist | Employee policies and processes | Knowledge search |
| Account specialist | Customer/account context | Customer lookup and knowledge search |

## Identity and memory

Gateway inbound authorization is AWS IAM. Runtime-to-Gateway requests are SigV4-signed with the Runtime execution role. AgentCore Memory stores turn pairs using actor and session identifiers. The sample accepts actor_id in the invocation payload for demonstration only; production must derive it from verified JWT claims or IAM principal mapping.

## Tool design

- lookup_customer_record: exact-key read, allowlisted response fields.
- search_support_knowledge: bounded demo scan returning up to five matching articles.

The scan is for small demo datasets only. Replace with Bedrock Knowledge Bases or OpenSearch for production. Enforce row-level and tenant authorization before exposing real data.

## Observability

AgentCore Runtime hosted invocations are automatically instrumented by the current AgentCore CLI. Structured logs emit agent_invocation_started, agent_invocation_completed and agent_invocation_failed with request/session IDs and model/region metadata. Enable CloudWatch Transaction Search to inspect traces. Do not log prompts, records, access tokens or PII.

## Threats and controls

- Prompt injection: retrieved text is untrusted and specialist prompts forbid following embedded instructions.
- Excessive data exposure: allowlisted response fields and exact-key lookup; identity/tenant authorization remains a required production integration.
- Tool misuse: deployed tools are read-only; writes require a separate human approval service and idempotent executor.
- Credential leakage: IAM roles and SigV4; no static AWS keys in source.
- Resource abuse: bounded inputs, Lambda timeouts and limited result count.
- Failure handling: generic client errors and structured server logs.

## Production acceptance gates

Add authenticated identity propagation, tenant/record authorization, private networking where required, KMS key review, retention controls, PII controls, alarms, DLQ/retry policy, load tests, red-team prompt-injection tests and a human-approved write workflow before connecting enterprise production data.
