# n8n AI Growth Workflows (Lite)

Free, MIT-licensed **n8n 1.x** starter workflows for indie founders and growth engineers. Every JSON template in this repo imports **inactive** with zero hardcoded keys and runs out of the box using public endpoints or local JavaScript nodes.

## Included Free Workflows

| Workflow | File | Nodes | What It Does Out of the Box |
|---|---|---:|---|
| **HN Buying-Intent Radar (Lite)** | [`workflows/01-hn-buying-intent-radar-lite.json`](workflows/01-hn-buying-intent-radar-lite.json) | 6 | Polls Hacker News Algolia API for commercial buying-intent phrases (`"looking for alternative to"`, `"willing to pay for"`), scores hits, and deduplicates leads. |
| **Public Pricing Watcher (Lite)** | [`workflows/02-public-pricing-change-watcher-lite.json`](workflows/02-public-pricing-change-watcher-lite.json) | 7 | Fetches public HTML pricing pages, extracts JSON-LD or currency prices, computes `%` delta against your baseline, and routes changes to an `IF` alert branch. |
| **B2B Lead Normalizer & ICP Gate (Lite)** | [`workflows/03-b2b-domain-normalizer-qualifier-lite.json`](workflows/03-b2b-domain-normalizer-qualifier-lite.json) | 6 | Accepts manual test leads or a live POST webhook, strips URLs/consumer free-mail domains (`gmail`, `yahoo`, etc.), and routes qualified B2B domains. |

## 30-Second Quick Start

1. Open your self-hosted or cloud **n8n 1.x** workspace.
2. Create a new workflow, open the top-right menu, and select **Import from File**.
3. Pick any JSON file from [`workflows/`](workflows/).
4. Review the yellow **Setup Note** on the canvas and click **Test Workflow**.
5. Attach your own destination node (Slack, Discord, Email, Google Sheets, or HubSpot) before flipping **Active** on.

### Local Validation

```bash
python3 scripts/validate_workflows.py
```

---

## Scaling Beyond Lite HTML/API Limits

The free Lite workflows intentionally stay lightweight (plain HTTP + public APIs). When you hit JavaScript-rendered pricing pages, multi-source Reddit + HN intent mining, or deep B2B enrichment, you can drop in hosted **Apify Actors** (pay-per-event, MCP-ready for Claude Desktop / Cursor / n8n HTTP Request):

| Use Case | Hosted Apify Actor (MCP Ready) |
|---|---|
| Reddit + HN commercial buying-intent lead mining | [owenlian_dev/reddit-hn-buying-intent-finder](https://apify.com/owenlian_dev/reddit-hn-buying-intent-finder) |
| B2B company contact, social & tech-stack enrichment | [owenlian_dev/b2b-lead-tech-enricher](https://apify.com/owenlian_dev/b2b-lead-tech-enricher) |
| SaaS competitor pricing tiers & changelog diff monitor | [owenlian_dev/saas-pricing-changelog-monitor](https://apify.com/owenlian_dev/saas-pricing-changelog-monitor) |
| B2B hiring intent & tech-budget signal extractor | [owenlian_dev/job-board-hiring-signal-intel](https://apify.com/owenlian_dev/job-board-hiring-signal-intel) |
| E-commerce product price, discount & review intel | [owenlian_dev/ecom-price-intel](https://apify.com/owenlian_dev/ecom-price-intel) |

Ready-to-paste Claude Desktop / Cursor MCP config: [`examples/claude-cursor-mcp.json`](examples/claude-cursor-mcp.json).

---

## Optional: Complete Pro Bundle

If you prefer pre-wired production templates (10 to 13 nodes with Slack/Sheets/Apollo/HubSpot wiring, 1-to-3 content repurposer, local **Page2LLM** Chrome clipper, 30 founder prompts, and a Python Streamable HTTP MCP starter server), see the one-time bundle here:

- [Founder AI Toolkit Store](https://founder-ai-toolkit-store.vercel.app/)

## License

MIT. Contributions, PRs, and extra free Lite templates are welcome.
