"""Read-only Lambda tools exposed as MCP tools by AgentCore Gateway."""
from __future__ import annotations

import os
import re
import boto3

REGION = os.getenv("AWS_REGION", "us-west-2")
CUSTOMER_TABLE = os.getenv("CUSTOMER_TABLE", "SupportCustomers")
KNOWLEDGE_TABLE = os.getenv("KNOWLEDGE_TABLE", "SupportKnowledge")
dynamodb = boto3.resource("dynamodb", region_name=REGION)


def lookup_customer(event: dict) -> dict:
    customer_id = str(event.get("customer_id", "")).strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]{2,64}", customer_id):
        return {"error": "Invalid customer_id"}
    item = dynamodb.Table(CUSTOMER_TABLE).get_item(
        Key={"customer_id": customer_id}, ConsistentRead=True
    ).get("Item")
    if not item:
        return {"found": False, "customer_id": customer_id}
    allowed = ("customer_id", "display_name", "department", "support_tier", "status")
    return {"found": True, **{key: item[key] for key in allowed if key in item}}


def search_knowledge(event: dict) -> dict:
    query = str(event.get("query", "")).strip()
    if len(query) < 3 or len(query) > 300:
        return {"error": "query must be 3-300 characters"}
    tokens = {token.lower() for token in re.findall(r"[A-Za-z0-9]{3,}", query)}
    items = dynamodb.Table(KNOWLEDGE_TABLE).scan(Limit=100).get("Items", [])
    matches = []
    for item in items:
        text = " ".join(str(item.get(k, "")) for k in ("title", "body", "tags")).lower()
        score = sum(1 for token in tokens if token in text)
        if score:
            matches.append((score, {
                "article_id": item.get("article_id"),
                "title": item.get("title"),
                "body": str(item.get("body", ""))[:2500],
            }))
    matches.sort(key=lambda pair: pair[0], reverse=True)
    return {"query": query, "results": [item for _, item in matches[:5]]}


def lambda_handler(event, context):
    """AgentCore Gateway passes tool arguments as event properties and tool name in context."""
    custom = getattr(getattr(context, "client_context", None), "custom", None) or {}
    full_name = custom.get("bedrockAgentCoreToolName", "")
    # Gateway tool names are target-name___tool-name.
    tool_name = full_name.split("___", 1)[-1]
    if tool_name == "lookup_customer_record":
        return lookup_customer(event)
    if tool_name == "search_support_knowledge":
        return search_knowledge(event)
    return {"error": "Unknown tool"}
