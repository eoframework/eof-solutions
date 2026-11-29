#!/usr/bin/env python3
"""
Intelligent Document Processing (2.0) -- Technology View

Shows platform services, networks and zones, security boundaries,
environments, and DR placement, per
eo-artifacts/common/architecture-diagrams.md. Does not show business
process detail -- that is the Application View
(see generate_application_diagram.py).

No .drawio source exists for this view; this generated diagram is the
fallback the specification explicitly allows (architecture-diagrams.md,
Conventions > Source).

Prerequisites:
    pip install diagrams
    sudo apt-get install graphviz  # or brew install graphviz on macOS

Usage:
    python3 generate_technology_diagram.py

Output:
    architecture-technology.png
"""

from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamodbTable
from diagrams.aws.integration import SQS, StepFunctions
from diagrams.aws.management import Cloudwatch, Config
from diagrams.aws.ml import AugmentedAi, Comprehend, Textract
from diagrams.aws.network import APIGateway, Endpoint, PrivateSubnet, VPC
from diagrams.aws.security import KMS, WAF, Cognito, Guardduty, SecretsManager
from diagrams.aws.storage import S3
from diagrams.aws.general import InternetAlt1

# EO Framework 2.0 cluster fill colors (architecture-diagrams.md > Conventions > Clusters)
EXTERNAL = {"bgcolor": "#F0F0F0", "style": "filled", "label": ""}
IDENTITY = {"bgcolor": "#F3E8FD", "style": "filled", "label": ""}
NETWORK = {"bgcolor": "#E8FDE8", "style": "filled", "label": ""}
SECURITY = {"bgcolor": "#FDE8E8", "style": "filled", "label": ""}
WORKLOAD = {"bgcolor": "#FDF8E8", "style": "filled", "label": ""}
MANAGEMENT = {"bgcolor": "#E8F4FD", "style": "filled", "label": ""}

graph_attr = {"fontsize": "16", "bgcolor": "white", "pad": "0.5"}
node_attr = {"fontsize": "12"}
edge_attr = {"fontsize": "10"}

with Diagram(
    "Intelligent Document Processing -- Technology View",
    filename="architecture-technology",
    show=False,
    direction="LR",
    graph_attr=graph_attr,
    node_attr=node_attr,
    edge_attr=edge_attr,
):

    internet = InternetAlt1("Internet")

    with Cluster("Edge Security (prod)", graph_attr=SECURITY):
        waf = WAF("WAF")

    with Cluster("Identity", graph_attr=IDENTITY):
        cognito = Cognito("User Pool")

    with Cluster("Network -- VPC (us-east-1)", graph_attr=NETWORK):
        subnet = PrivateSubnet("Private Subnet\n(Lambda, optional)")
        endpoints = Endpoint("VPC Endpoints\n(S3, DynamoDB)")
        subnet >> Edge(label="PrivateLink", style="dashed", color="gray") >> endpoints

    with Cluster("Workload -- Production (us-east-1)", graph_attr=WORKLOAD):
        api = APIGateway("REST API")
        lambda_fn = Lambda("Orchestrator\n(python3.12, arm64)")
        workflow = StepFunctions("Step Functions")
        queue = SQS("Processing Queue")
        textract = Textract("Textract")
        comprehend = Comprehend("Comprehend")
        review = AugmentedAi("Augmented AI")
        s3_in = S3("Input Bucket")
        ddb = DynamodbTable("Results Table")
        s3_out = S3("Output Bucket")

    with Cluster("DR Region (us-west-2) -- Standby", graph_attr=NETWORK):
        s3_replica = S3("Input Bucket\nReplica")
        ddb_replica = DynamodbTable("Results Table\nReplica")

    with Cluster("Security & Governance", graph_attr=SECURITY):
        kms = KMS("KMS Keys")
        secrets = SecretsManager("Secrets Manager")
        guardduty = Guardduty("GuardDuty")
        config = Config("Config Rules")

    with Cluster("Management", graph_attr=MANAGEMENT):
        logs = Cloudwatch("Logs, Metrics\n& Dashboards")

    # Ingress
    internet >> Edge(label="HTTPS") >> waf
    waf >> Edge(label="HTTPS") >> api
    api >> Edge(label="Authenticate", style="dotted", color="purple") >> cognito
    api >> Edge(label="Invoke") >> lambda_fn

    # Orchestration and processing
    lambda_fn >> subnet
    lambda_fn >> Edge(label="Start Execution") >> workflow
    lambda_fn >> Edge(label="Enqueue") >> queue
    workflow >> Edge(label="Invoke") >> textract
    workflow >> Edge(label="Invoke") >> comprehend
    workflow >> Edge(label="Invoke") >> review

    # Data access via VPC endpoints
    endpoints >> Edge(style="dashed", color="gray") >> s3_in
    endpoints >> Edge(style="dashed", color="gray") >> ddb
    textract >> Edge(label="Store Results") >> ddb
    comprehend >> Edge(label="Store Results") >> ddb
    ddb >> Edge(label="Export") >> s3_out

    # Security and governance -- one summarizing edge, not one per resource,
    # to keep the diagram readable; all data stores are encrypted at rest
    # per the automation security baseline regardless of whether it is drawn.
    kms >> Edge(
        label="Encryption, Secrets, Threat Detection, Compliance",
        style="dotted",
        color="blue",
    ) >> ddb

    # Monitoring -- one summarizing edge rather than one per workload node
    workflow >> Edge(label="Logs & Metrics", style="dashed", color="gray") >> logs

    # Disaster recovery
    s3_in >> Edge(label="Cross-Region Replication", style="dashed", color="gray") >> s3_replica
    ddb >> Edge(label="Global Table Replication", style="dashed", color="gray") >> ddb_replica

print("Diagram generated: architecture-technology.png")
