# Architecture Diagrams

Two required views, per [architecture-diagrams.md](https://github.com/eoframework/eof-specifications/blob/main/eo-artifacts/common/architecture-diagrams.md):

| View | File | Shows |
|------|------|-------|
| Application | `architecture-application.png` | Functional components, users and external systems, key data flows, integration points |
| Technology | `architecture-technology.png` | Platform services, networks and zones, security boundaries, environments, DR placement |

## Source

No `.drawio` source exists for either view. Both are generated with the Python [`diagrams`](https://diagrams.mingrammer.com/) library against graphviz — the fallback the specification explicitly allows when no draw.io source exists (architecture-diagrams.md, Conventions > Source).

To regenerate after an architecture change:

```bash
pip install diagrams
# graphviz must also be installed (apt-get install graphviz / brew install graphviz)
python3 generate_application_diagram.py
python3 generate_technology_diagram.py
```

Cluster fill colors and edge styles follow the conventions in architecture-diagrams.md exactly (Management/Security/Network/Workload/Identity/External role colors; solid for synchronous calls, dashed for async/events, dashed grey for replication and log forwarding, dotted blue for management/governance, dotted purple for identity/authentication).
