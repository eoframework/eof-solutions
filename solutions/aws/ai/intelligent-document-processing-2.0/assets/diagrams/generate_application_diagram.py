#!/usr/bin/env python3
"""
Intelligent Document Processing (2.0) -- Application View

Shows functional components, users and external systems, key data flows,
and integration points, per eo-artifacts/common/architecture-diagrams.md.
Does not show network addressing or instance sizes -- that is the
Technology View (see generate_technology_diagram.py).

No .drawio source exists for this view; this generated diagram is the
fallback the specification explicitly allows (architecture-diagrams.md,
Conventions > Source).

Prerequisites:
    pip install diagrams
    sudo apt-get install graphviz  # or brew install graphviz on macOS

Usage:
    python3 generate_application_diagram.py

Output:
    architecture-application.png
"""

from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamodbTable
from diagrams.aws.integration import SNS, StepFunctions
from diagrams.aws.ml import AugmentedAi, Comprehend, Textract
from diagrams.aws.network import APIGateway
from diagrams.aws.security import Cognito
from diagrams.aws.storage import S3
from diagrams.aws.general import Client, Users

# EO Framework 2.0 cluster fill colors (architecture-diagrams.md > Conventions > Clusters)
EXTERNAL = {"bgcolor": "#F0F0F0", "style": "filled", "label": ""}
IDENTITY = {"bgcolor": "#F3E8FD", "style": "filled", "label": ""}
WORKLOAD = {"bgcolor": "#FDF8E8", "style": "filled", "label": ""}

graph_attr = {"fontsize": "16", "bgcolor": "white", "pad": "0.5"}
node_attr = {"fontsize": "12"}
edge_attr = {"fontsize": "10"}

with Diagram(
    "Intelligent Document Processing -- Application View",
    filename="architecture-application",
    show=False,
    direction="LR",
    graph_attr=graph_attr,
    node_attr=node_attr,
    edge_attr=edge_attr,
):

    with Cluster("Client & Source Systems", graph_attr=EXTERNAL):
        users = Users("Client Users")
        source_systems = Client("Source Systems\n(email, ERP, SFTP)")

    with Cluster("Identity", graph_attr=IDENTITY):
        cognito = Cognito("User Pool")

    with Cluster("Document Ingestion", graph_attr=WORKLOAD):
        api = APIGateway("REST API")
        s3_input = S3("Input Bucket")

    with Cluster("Processing Orchestration", graph_attr=WORKLOAD):
        workflow = StepFunctions("Processing\nWorkflow")

    with Cluster("AI/ML Extraction", graph_attr=WORKLOAD):
        textract = Textract("Text, Form & Table\nExtraction")
        comprehend = Comprehend("Entity & PII\nDetection")

    with Cluster("Human Review", graph_attr=WORKLOAD):
        review = AugmentedAi("Low-Confidence\nReview")

    with Cluster("Results & Notification", graph_attr=WORKLOAD):
        results = DynamodbTable("Processing Status\n& Results")
        s3_output = S3("Output Bucket")
        notify = SNS("Completion\nNotifications")

    # Submission
    users >> Edge(label="HTTPS / Upload") >> api
    source_systems >> Edge(label="HTTPS / API") >> api
    api >> Edge(label="Authenticate", style="dotted", color="purple") >> cognito
    api >> Edge(label="Store Document") >> s3_input

    # Orchestration
    s3_input >> Edge(label="S3 Event", style="dashed") >> workflow
    workflow >> Edge(label="Extract") >> textract
    workflow >> Edge(label="Analyze") >> comprehend

    # Human review branch (low-confidence extractions only)
    textract >> Edge(label="Low Confidence", style="dashed") >> review
    comprehend >> Edge(label="Low Confidence", style="dashed") >> review

    # Results
    textract >> Edge(label="Store Results") >> results
    comprehend >> Edge(label="Store Results") >> results
    review >> Edge(label="Store Reviewed Results") >> results
    results >> Edge(label="Export") >> s3_output

    # Notification back to source
    workflow >> Edge(label="Events / Completion", style="dashed") >> notify
    notify >> Edge(label="Events / Notify", style="dashed") >> source_systems

print("Diagram generated: architecture-application.png")
