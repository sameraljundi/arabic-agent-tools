# Shared

Tools and assets used by all four projects. See "Full list of contents" in the [toolkit plan](../docs/shared-agent-toolkit-plan.md).

- `tools/`: the shared MCP tool server (FastMCP) and its tools: search, document ingestion, Arabic normalisation, dialect detection and rewrite to MSA, personal-data masking, guard model.
- `arabic-ai-hub/`: the Arabic AI Hub site (SvelteKit, Arabic and English), with the catalogue data in `src/lib/data/catalogue.json` and quickstart notebooks. The script that builds the catalogue data (make_data.py) isn't here yet.
- `assets/`: Arabic language assets: Syrian places gazetteer, Syrian names list, glossaries, and the shared voice layer's models and configs.

Large data and recordings should live outside Git (for example object storage), with only manifests and scripts here.
