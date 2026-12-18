# Enterprise AI Gateways — December 18, 2026

Added an AI Gateways tab with 20 products in four groups: dedicated gateways, API-management
platforms, cloud/data-platform gateways, and managed model routers. The comparison covers
deployment, identity, budgets, routing, guardrails, administrative audits, observability,
MCP, and A2A. Readers can search aliases, filter capabilities and deployment, select a
shortlist, and open the sources and edition scope for individual claims.

`data/ai-gateways.json` is the canonical gateway inventory. Five entries moved from Hosting:
OpenRouter, Portkey, Helicone Gateway, Hugging Face Inference Providers, and Langfuse AI Gateway.
Their earlier sources are preserved. Related hosting and agent products link to the new
entries; dedicated inference services remain in Hosting. Six existing milestones moved to
the gateway timeline domain and three dated announcements were added. Current totals are
66 hosting options, 20 gateways, 49 app-agent options, 32 coding tools, and 181 tool milestones.
The 498 model entries from the earlier refresh are unchanged.

Coverage includes LiteLLM, Bifrost, Prisma AIRS AI Gateway (formerly Portkey), Langfuse,
Helicone, agentgateway, AgentRouter (formerly Envoy AI Gateway), Kong, Azure API Management,
Apigee, Tyk, WSO2, IBM API Connect, AWS AgentCore, Databricks Unity Gateway, Snowflake Cortex,
Cloudflare, Vercel, OpenRouter, and Hugging Face Inference Providers.

Every capability records an edition, scope, status, and references to primary sources.
“Not verified” means the reviewed evidence does not establish support. It is not a negative
product claim. Request tracing does not establish administrative-change auditing, and a
product-specific MCP server does not establish MCP gateway support. Deployment location
does not determine the location of upstream inference. This is curated coverage, not an
exhaustive market survey or a security certification.

Notable evidence and lifecycle decisions:

- [Kong AI Management 2.4](https://www.konghq.com/blog/product-releases/ai-management-2-4)
  supplies the December 17 routing, policy, and observability milestone.
- [WSO2's August 25 announcement](https://wso2.com/about/news/wso2-makes-ai-workspace-self-hostable/)
  establishes self-hosted AI Workspace and cost controls.
- [Snowflake's December 8 release](https://docs.snowflake.com/en/release-notes/2026/other/2026-12-08-cortex-ai-gateway-tools-ga)
  distinguishes generally available Tools from preview client integrations and the paid
  Advanced Governance controls.
- [Langfuse's November 9 launch](https://langfuse.com/blog/introducing-gateway) is recorded
  as public beta. Cloudflare's [Policies](https://developers.cloudflare.com/ai-gateway/features/policies/)
  are also marked preview.
- [Experiential's December announcement](https://www.experientiallabs.ai/blog/observability-and-helicone)
  documents Helicone's acquisition and planned infrastructure migration while preserving
  existing customer interfaces. The older March maintenance announcement remains historical
  evidence; its unavailable page is labeled in the source list.
- IBM is represented by [API Connect AI Gateway](https://cloud.ibm.com/docs/apiconnect?topic=apiconnect-v12rioverview).
  The separate watsonx model-gateway preview was not added as a current offering because IBM's
  [announcement index](https://paver.cloud.ibm.com/status?selected=announcement) lists a
  September 29 beta-closure notice. The full notice requires login, so no shutdown date or
  replacement relationship is inferred.

The generator, timeline, logo checker, and refresh workflow now include gateways. The merge
utility retains source history and accepts structured capability updates by stable gateway
ID. Validation checks cover category mappings, source references, dates, and cross-links;
regression tests cover evidence preservation and repeatable merges.

Validation passed: all seven tabs, all gateway category/deployment/capability filters,
alias searches, empty results, selection across filters, comparison, source details,
hosting cross-links, reloadable deep links, and desktop/mobile navigation. The mobile
comparison keeps its final capability column clear of the pinned name column. No browser
JavaScript errors were observed. Generated HTML matches the data and template. All new
logos resolve; the eight existing generic fallbacks elsewhere in the inventory are unchanged.
