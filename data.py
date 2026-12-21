"""AI Agent Frameworks Directory — curated registry.

A catalog of open-source frameworks for building LLM agents: orchestration /
workflow engines, multi-agent collaboration frameworks, lightweight code-first
SDKs, and fuller platform/vendor SDKs. Entries are public projects catalogued
with links — no third-party code is vendored here.

Each entry records: name, organization, category, primary language, license, a
short note, and a repository link. Specs reflect public info at time of writing —
verify against the source. Curation is best-effort and community-correctable via
PRs; if a license is uncertain, the entry is omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    orchestration = "orchestration"
    multi_agent = "multi_agent"
    code_first_sdk = "code_first_sdk"
    platform_sdk = "platform_sdk"

    @property
    def label(self) -> str:
        return {
            "orchestration": "Orchestration / Workflow Graphs",
            "multi_agent": "Multi-Agent Collaboration",
            "code_first_sdk": "Lightweight Code-First SDKs",
            "platform_sdk": "Platform & Vendor SDKs",
        }[self.value]


@dataclass(frozen=True)
class Framework:
    name: str
    org: str
    category: Category
    language: str
    license: str
    repo: str
    note: str = ""
    open_source: bool = True
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public agent frameworks (links only; no code vendored).
# ---------------------------------------------------------------------------
FRAMEWORKS: list[Framework] = [
    # --- Orchestration / workflow graphs ---
    Framework("LangGraph", "LangChain", Category.orchestration, "Python/JS", "MIT",
              "https://github.com/langchain-ai/langgraph",
              note="Build stateful agents as graphs with cycles, persistence, and HITL.",
              tags=("graph", "stateful", "popular")),
    Framework("Griptape", "Griptape", Category.orchestration, "Python", "Apache-2.0",
              "https://github.com/griptape-ai/griptape",
              note="Structured framework with pipelines/workflows, tools, and memory.",
              tags=("pipelines", "structured")),
    Framework("AgentScope", "Alibaba (ModelScope)", Category.orchestration, "Python", "Apache-2.0",
              "https://github.com/modelscope/agentscope",
              note="Message-passing platform for robust multi-agent applications.",
              tags=("message-passing", "robust")),
    Framework("org-brain-generator", "Teleion Labs", Category.orchestration, "Python", "MIT",
              "https://github.com/Amarel-Taylor-Scott/org-brain-generator",
              note="Pure-stdlib Org Brain workspace generator, 0-100 analog contention engine, bi-temporal episode ingester, RFC 8785 delta sync, and STDIO/HTTP MCP server (teleionlabs.com).",
              tags=("org-brain", "mcp", "memory", "graph")),
    Framework("deterministic-loop-fence", "Teleion Labs", Category.orchestration, "Python", "MIT",
              "https://github.com/Amarel-Taylor-Scott/deterministic-loop-fence",
              note="Zero-dependency loop circuit breaker and state-transition verifier for autonomous agent workflows.",
              tags=("safety", "guardrails", "loops")),

    # --- Multi-agent collaboration ---
    Framework("CrewAI", "CrewAI", Category.multi_agent, "Python", "MIT",
              "https://github.com/crewAIInc/crewAI",
              note="Role-based crews of collaborating agents; standalone (no LangChain).",
              tags=("roles", "crews", "popular")),
    Framework("AutoGen", "Microsoft", Category.multi_agent, "Python/.NET", "MIT",
              "https://github.com/microsoft/autogen",
              note="Multi-agent conversation framework with an event-driven core.",
              tags=("conversation", "research")),
    Framework("MetaGPT", "MetaGPT", Category.multi_agent, "Python", "MIT",
              "https://github.com/geekan/MetaGPT",
              note="Assigns SOP roles (PM, architect, engineer) to an agent team.",
              tags=("sop", "software-company")),
    Framework("CAMEL", "CAMEL-AI", Category.multi_agent, "Python", "Apache-2.0",
              "https://github.com/camel-ai/camel",
              note="Framework for studying communicative/role-playing multi-agent systems.",
              tags=("role-playing", "research")),
    Framework("ChatDev", "OpenBMB", Category.multi_agent, "Python", "Apache-2.0",
              "https://github.com/OpenBMB/ChatDev",
              note="Virtual software company of agents collaborating via chat.",
              tags=("software", "collaboration")),
    Framework("Swarm", "OpenAI", Category.multi_agent, "Python", "MIT",
              "https://github.com/openai/swarm",
              note="Minimal educational multi-agent handoff framework (superseded by Agents SDK).",
              tags=("educational", "handoffs")),

    # --- Lightweight code-first SDKs ---
    Framework("OpenAI Agents SDK", "OpenAI", Category.code_first_sdk, "Python/JS", "MIT",
              "https://github.com/openai/openai-agents-python",
              note="Lightweight SDK for agents, handoffs, guardrails, and tracing.",
              tags=("handoffs", "guardrails")),
    Framework("Pydantic AI", "Pydantic", Category.code_first_sdk, "Python", "MIT",
              "https://github.com/pydantic/pydantic-ai",
              note="Type-safe agent framework with structured outputs (FastAPI-style DX).",
              tags=("type-safe", "structured")),
    Framework("smolagents", "Hugging Face", Category.code_first_sdk, "Python", "Apache-2.0",
              "https://github.com/huggingface/smolagents",
              note="Minimal library for code-writing agents (~1k lines core).",
              tags=("minimal", "code-agents")),
    Framework("Vercel AI SDK", "Vercel", Category.code_first_sdk, "TypeScript", "Apache-2.0",
              "https://github.com/vercel/ai",
              note="TS toolkit for tool-calling agents and streaming UIs.",
              tags=("typescript", "streaming")),
    Framework("Mirascope", "Mirascope", Category.code_first_sdk, "Python", "MIT",
              "https://github.com/Mirascope/mirascope",
              note="Lightweight, provider-agnostic building blocks for LLM apps/agents.",
              tags=("provider-agnostic", "lightweight")),
    Framework("replay-diff-kit", "Teleion Labs", Category.code_first_sdk, "Python", "MIT",
              "https://github.com/Amarel-Taylor-Scott/replay-diff-kit",
              note="Deterministic agent and simulation replay debugger with FNV-1a state-hash divergence bisection and versioned snapshot diffs.",
              tags=("replay", "debugging", "deterministic")),
    Framework("claim-consistency-auditor", "Teleion Labs", Category.code_first_sdk, "Python", "MIT",
              "https://github.com/Amarel-Taylor-Scott/claim-consistency-auditor",
              note="Pure-stdlib multi-document claim provenance and contradiction verification SDK for research agents.",
              tags=("verification", "claims", "grounding")),

    # --- Platform & vendor SDKs ---
    Framework("Agno", "Agno", Category.platform_sdk, "Python", "MPL-2.0",
              "https://github.com/agno-agi/agno",
              note="Full-stack framework for multi-agent systems with memory/knowledge (was Phidata).",
              tags=("full-stack", "memory")),
    Framework("Letta", "Letta", Category.platform_sdk, "Python", "Apache-2.0",
              "https://github.com/letta-ai/letta",
              note="Stateful agents with long-term memory (formerly MemGPT).",
              tags=("memory", "stateful")),
    Framework("SuperAGI", "SuperAGI", Category.platform_sdk, "Python", "MIT",
              "https://github.com/TransformerOptimus/SuperAGI",
              note="Dev-first autonomous agent platform with a GUI and tools.",
              tags=("autonomous", "gui")),
    Framework("Semantic Kernel", "Microsoft", Category.platform_sdk, "C#/Python/Java", "MIT",
              "https://github.com/microsoft/semantic-kernel",
              note="Enterprise SDK to orchestrate LLMs, plugins, planners, and memory.",
              tags=("enterprise", "plugins")),
    Framework("Google ADK", "Google", Category.platform_sdk, "Python/Java", "Apache-2.0",
              "https://github.com/google/adk-python",
              note="Agent Development Kit used to build Google's own agents.",
              tags=("google", "vendor")),
    Framework("Strands Agents", "AWS", Category.platform_sdk, "Python", "Apache-2.0",
              "https://github.com/strands-agents/sdk-python",
              note="Model-driven agent SDK (used inside AWS).",
              tags=("aws", "model-driven")),
]
