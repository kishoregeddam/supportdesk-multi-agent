"""Seed non-sensitive sample rows into the demo DynamoDB tables."""
import os
import boto3

region = os.getenv("AWS_REGION", "us-west-2")
ddb = boto3.resource("dynamodb", region_name=region)

customers = ddb.Table(os.getenv("CUSTOMER_TABLE", "SupportCustomers"))
knowledge = ddb.Table(os.getenv("KNOWLEDGE_TABLE", "SupportKnowledge"))

with customers.batch_writer() as batch:
    batch.put_item(Item={
        "customer_id": "DEMO-1001",
        "display_name": "Demo Employee",
        "department": "IT",
        "support_tier": "standard",
        "status": "active",
    })

with knowledge.batch_writer() as batch:
    batch.put_item(Item={
        "article_id": "KB-RESET-001",
        "title": "Password reset and account recovery",
        "body": "Use the approved corporate identity portal to reset a password. Verify identity with the configured MFA factor. If MFA is unavailable or the account is locked, contact the service desk for identity verification. Never share passwords or one-time codes with support staff.",
        "tags": ["password", "reset", "account", "MFA", "locked"],
    })
    batch.put_item(Item={
        "article_id": "KB-VPN-002",
        "title": "VPN connection troubleshooting",
        "body": "Confirm the device is online, update the approved VPN client, verify the employee account is active, and retry using the corporate VPN profile. If the issue persists, collect the client error code and open a service desk incident.",
        "tags": ["VPN", "network", "remote access", "connectivity"],
    })

print("Seeded demo customer DEMO-1001 and two support knowledge articles.")
