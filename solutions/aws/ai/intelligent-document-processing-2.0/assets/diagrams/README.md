# Architecture Diagrams

Two required views, per [architecture-diagrams.md](https://github.com/eoframework/eof-specifications/blob/main/eo-artifacts/common/architecture-diagrams.md):

| View | File | Shows |
|------|------|-------|
| Application | `architecture-application.drawio` / `.png` | Functional components, users and external systems, key data flows, integration points |
| Technology | `architecture-technology.drawio` / `.png` | Platform services, networks and zones, security boundaries, environments, DR placement |

## Source

The `.drawio` file is authoritative for each view. The `.png` is exported from it and never edited separately (architecture-diagrams.md, Conventions > Source). Open the `.drawio` files directly in [draw.io](https://www.diagrams.net/) (desktop or web) to edit.

To regenerate the `.png` files after an edit:

```bash
python3 export_drawio.py
```

The script looks for a `drawio` CLI on `PATH` first, then falls back to a Windows-side draw.io desktop install (for WSL environments). Install draw.io desktop, or export manually from the app, if neither is found.

Cluster fill colors and edge styles follow the conventions in architecture-diagrams.md exactly (Management/Security/Network/Workload/Identity/External role colors; solid for synchronous calls, dashed for async/events, dashed grey for replication and log forwarding, dotted blue for management/governance, dotted purple for identity/authentication). Every AWS component uses its official draw.io AWS4 stencil in its AWS category colour (for example, Artificial Intelligence #01A88D, Application Integration #E7157B, Security #DD344C, Storage #7AA116), with the style string exactly as the AWS shape panel produces it. Client users, source systems and the internet use the AWS4 General Resources glyphs; the private subnet uses the AWS4 Private subnet group. To add or swap an icon, drag it from the AWS shape panel in draw.io (or copy its style via Edit Style) so the stencil name and colour stay authoritative.
