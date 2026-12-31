# Arabic agent tools

Shared tools, assets and plans for four Arabic AI agent projects: the Syrian legal AI, the Syrian farming AI, the Syria tourism guide, and Arabic speech and dialects.

The plan is one shared MCP tool server and one shared Arabic and voice layer that every project's agent calls, with each project keeping its own prompts, content and front end.

## What's here

| Folder | What goes in it |
| --- | --- |
| `docs/` | Plans and research: the shared toolkit plan and the Arabic AI tools catalogue |
| `shared/` | Tools and assets every project uses (tool server, Arabic text tools, gazetteer, names list, voice layer) |
| `legal/` | Syrian legal AI: law corpus notes, test questions, rules |
| `farming/` | Syrian farming AI: Q&A set, crop and pesticide data, safety rules |
| `tourism/` | Syria tourism guide: question set, places data, rules |
| `speech-dialects/` | Arabic speech and dialects: recording plan, transcription guide, test sets |

## Key documents

- [Shared agent toolkit plan](docs/shared-agent-toolkit-plan.md): architecture, what each project uses, full list of contents, dialect voice data plan, build order.
- [Arabic AI tools catalogue](docs/arabic-tools-catalogue.md): about 100 tools and 25 datasets scored 1 to 5, gap map, dialect-by-dialect speech notes.

Both were copied from Claude Docs on Dec 31, 2026 (toolkit plan rev 13, catalogue rev 40). The Claude Docs are the live versions.
