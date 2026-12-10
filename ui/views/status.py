"""Status page: which services are running, the language model (switchable), the settings, the theme, and a reset."""
from __future__ import annotations

import streamlit as st

from ui.components import theme
from ui.components.api import API_URL, api, api_get, api_post
from ui.components.markdown import md

SERVICES = [("database", "Database", "Postgres + pgvector"), ("llm", "LLM", "Language model"),
            ("ollama", "Ollama", "Ollama (embeddings, local chat)"),
            ("mcp_travel", "Travel", "Travel tools (MCP)"), ("mcp_email", "Email", "Email tools (MCP)"),
            ("mcp_calendar", "Calendar", "Calendar tools (MCP)")]
BACKENDS = {"google": "Google Calendar", "serpapi": "SerpAPI (live)"}


def dot(ok: bool | None) -> str:
    return "🟢" if ok else ("⚪" if ok is None else "🔴")


def _kv(rows: list[tuple[str, object]]) -> None:
    """Label / value pairs, one per line: grey label, value after it."""
    st.markdown(md("  \n".join(f":gray[{k}] &nbsp;·&nbsp; {v if v not in (None, '') else '—'}" for k, v in rows)))


def _yes(v: bool) -> str:
    return "on" if v else "off"


def status_tab(health: dict | None, api_url: str) -> None:
    if health is None:
        st.error(f"The API isn't reachable at {api_url}. Start everything with `uv run scripts/dev.py`.", icon="🔴")
        return
    ok_count = sum(bool(health.get(k, {}).get("ok")) for k, _, _ in SERVICES)
    st.markdown(f"**{ok_count} of {len(SERVICES)} services running** · API at `{api_url}`")
    cols = st.columns(2)
    for i, (key, _short, label) in enumerate(SERVICES):
        info = health.get(key, {})
        with cols[i % 2].container(border=True):
            backend = f" · :blue-badge[{BACKENDS.get(info.get('backend'), info.get('backend'))}]" if info.get("backend") else ""
            st.markdown(f"{dot(info.get('ok'))} **{label}**{backend}")
            details = []
            if key == "database" and info.get("ok"):
                details.append(f"{info['documents']} documents · {info['chunks']} passages")
            if key == "llm" and info.get("provider"):
                details.append(f"{info['label']} · `{info['model']}`" +
                               (" · ☁️ questions and passages leave this machine" if info.get("cloud") else " · local"))
            if key == "ollama":
                chat = info.get("chat_model_pulled")
                chat_txt = "not in use (a cloud model is answering)" if chat is None else ("✓" if chat else "✗ not pulled")
                details.append(f"chat model {chat_txt} · "
                               f"embedding model {'✓' if info.get('embed_model_pulled') else '✗ not pulled'}")
                for m in info.get("loaded", []):
                    details.append(f"{m['model']}: {m['gpu_percent']}% on GPU" +
                                   ("" if m["gpu_percent"] == 100 else " ⚠️ spilled to CPU"))
            if key.startswith("mcp_") and info.get("ok"):
                details.append(f"{len(info.get('tools') or [])} tools: {', '.join(info.get('tools') or [])}")
            if not info.get("ok") and info.get("error"):
                details.append(f"⚠️ {info['error']}")
            if info.get("warning"):
                details.append(f"⚠️ {info['warning']}")
            st.caption(md("  \n".join(details) or "—"))
    if health.get("mcp_travel", {}).get("ok"):
        t = api_get("/travel/info") or {}
        left = t.get("searches_left_at_serpapi")
        st.caption(md(f"SerpAPI live searches this month: {t.get('live_searches', '?')} / {t.get('monthly_limit', '?')} "
                      f"(safety cap){'' if left is None else f' · {left} left on your plan'}"
                      + ("" if t.get("key_set") else " · ⚠️ no SERPAPI_API_KEY: trip planning won't work")))
    if st.button("Refresh", icon="🔄", key="settings-refresh"):
        st.rerun()


def model_tab() -> None:
    """Pick the provider and model that answer. Keys are never shown or entered here: they live in .env."""
    data, err = api("GET", "/settings/llm")
    if err or not data:
        st.warning("Model settings are unavailable while the API is down.")
        return
    if msg := st.session_state.pop("llm_msg", None):
        (st.error if msg[0] == "error" else st.success)(msg[1])
    active, default = data["active"], data["default"]
    provs = {p["name"]: p for p in data["providers"]}
    if active["cloud"]:
        st.warning(f"**{active['label']}** is answering. Your questions and the matching document passages are sent to "
                   f"{active['label']}; the documents themselves and their embeddings stay on this machine.",
                   icon=":material/cloud_upload:")
    else:
        st.info("A local Ollama model is answering: nothing leaves this machine.", icon=":material/computer:")
    with st.container(border=True):
        where = "on this page" if active["source"] == "status page" else "in .env"
        st.markdown(md(f"**Answering now:** {active['label']} · `{active['model']}`  \n:gray[chosen {where}]"))
        names = list(provs)
        left, right = st.columns(2)
        name = left.selectbox("Provider", names, index=names.index(active["provider"]), key="llm-provider",
                              format_func=lambda n: provs[n]["label"] + ("" if provs[n]["available"] else " (not set up)"))
        p = provs[name]
        models = p["models"]
        if not p["available"] or not models:
            right.selectbox("Model", [p["default_model"] or "—"], disabled=True, key=f"llm-model-{name}-off")
            hint = (p["reason"] or "no chat models pulled") + (
                ". Start Ollama and pull a model (`ollama pull <model>`)." if name == "ollama"
                else f". Add `{name.upper()}_API_KEY=...` to `.env`, then restart the API.")
            st.caption(md(f"⚠️ {hint}"))
            model = None
        else:
            if name == active["provider"] and active["model"] in models:
                current = active["model"]
            else:
                current = p["default_model"] if p["default_model"] in models else models[0]
            model = right.selectbox("Model", models, index=models.index(current), key=f"llm-model-{name}")
        go, back = st.columns(2)
        if go.button("Use this model", type="primary", icon=":material/check:", use_container_width=True, key="llm-apply",
                     disabled=model is None or (name, model) == (active["provider"], active["model"])):
            _, err = api("PUT", "/settings/llm", {"provider": name, "model": model})
            st.session_state.llm_msg = ("error", err) if err else ("ok", f"Now using {p['label']} · {model}.")
            st.rerun()
        if back.button("Back to the .env default", icon=":material/restart_alt:", use_container_width=True,
                       key="llm-reset", disabled=active["source"] != "status page"):
            _, err = api("DELETE", "/settings/llm")
            st.session_state.llm_msg = ("error", err) if err else ("ok", "Back to the model set in .env.")
            st.rerun()
    st.caption(md(f"Default from `.env`: {provs[default['provider']]['label']} · `{default['model']}`. "
                  "The cloud models you may pick are listed in `OPENAI_MODELS` and `GROQ_MODELS` in `.env`. "
                  "API keys are read from `.env` only: they're never shown or entered here."))


def system_tab() -> None:
    info = api_get("/system")
    if not info:
        st.warning("System details are unavailable while the API is down.")
        return
    a, m, r, ag, u, sv = (info[k] for k in ("api", "model", "rag", "agents", "user", "services"))
    llm = info.get("llm") or {}
    left, right = st.columns(2)
    with left.container(border=True):
        st.markdown("**🧠 Model**")
        keys = llm.get("keys_set") or {}
        _kv([("Answering", f"{llm.get('label', '?')} · `{llm.get('model', '?')}` (chosen {llm.get('chosen_on', '?')})"),
             ("Cloud keys in .env", f"OpenAI {'✓' if keys.get('openai') else '✗'} · Groq {'✓' if keys.get('groq') else '✗'}"),
             ("Ollama chat model", f"`{m['chat_model']}`"), ("Embeddings", f"`{m['embed_model']}` ({m['embed_dim']}-d)"),
             ("Context", f"{m['context_tokens']:,} tokens"), ("Embeddings on CPU", _yes(m["embeddings_on_cpu"])),
             ("Reasoning text", "off" if m["thinking_disabled"] else "allowed"), ("Ollama", f"`{m['ollama_url']}`"),
             ("Kept loaded", m["keep_alive"])])
    with right.container(border=True):
        st.markdown("**🔌 API**")
        _kv([("Address", f"`{a['url']}`"), ("Version", a["version"]), ("Python", a["python"]),
             ("Request timeout", f"{a['request_timeout_s']:.0f} s"), ("API docs", f"[{a['url']}/docs]({a['url']}/docs)")])
    left, right = st.columns(2)
    with left.container(border=True):
        st.markdown("**📚 Document search (RAG)**")
        _kv([("Passages per answer", r["top_k"]), ("Relevance gate", f"distance ≤ {r['relevance_gate']}"),
             ("Passage size", f"{r['chunk_size']} chars, {r['chunk_overlap']} overlap"),
             ("Max context", f"{r['max_context_chars']:,} chars")])
    with right.container(border=True):
        st.markdown("**🤖 Agents and you**")
        _kv([("Model settles unclear follow-ups", _yes(ag["llm_followups"])),
             ("Home city", u["home_city"]), ("Manager (drafts go to)", u["manager_email"]), ("Your name", u["name"])])
    with st.container(border=True):
        st.markdown("**🗄️ Services**")
        _kv([("Database", f"`{sv['database']}`"), ("Travel tools", f"`{sv['travel']}`"),
             ("Email tools", f"`{sv['email']}`"), ("Calendar tools", f"`{sv['calendar']}`")])
    st.caption("Change these in `.env` and restart. Keys and passwords are never shown here.")


def reset_tab() -> None:
    chats = api_get("/sessions", {"limit": 200}) or []
    drafts = api_get("/drafts") or []
    trip_rows = api_get("/trips", {"limit": 200}) or []
    events = api_get("/events") or []
    with st.container(border=True):
        st.markdown("#### 🧨 Full reset")
        st.markdown(md(f"Permanently deletes **{len(chats)} chat{'s' * (len(chats) != 1)}**, "
                       f"**{len(drafts)} email draft{'s' * (len(drafts) != 1)}**, "
                       f"**{len(trip_rows)} trip{'s' * (len(trip_rows) != 1)}** (with their history) and "
                       f"**{len(events)} calendar event{'s' * (len(events) != 1)}** the assistant added."))
        st.caption("Company documents are kept. With Google Calendar, only events the assistant created are removed; "
                   "your own events are never touched. This can't be undone.")
        typed = st.text_input("Type **CONFIRM** to continue", key="reset-confirm", placeholder="CONFIRM")
        if st.button("Delete everything", type="primary", icon="🗑️", use_container_width=True,
                     disabled=typed != "CONFIRM", key="reset-go"):
            with st.spinner("Deleting…"):
                data, err = api_post("/admin/reset", {"confirm": typed})
            if err:
                st.error(err)
                return
            def n(key: str, word: str) -> str:
                k = int(data.get(key) or 0)
                return f"{k} {word}{'' if k == 1 else 's'}"
            done = (f"Deleted {n('chats', 'chat')}, {n('email_drafts', 'draft')}, {n('trips', 'trip')} and "
                    f"{n('calendar_events', 'calendar event')}. Documents were kept.")
            st.session_state.reset_msg = (done, data.get("errors") or [])
            st.session_state.pop("reset-confirm", None)
            st.session_state.history, st.session_state.session_id = [], None   # the open chat is gone too
            st.query_params.clear()
            st.rerun()


def render(health: dict | None) -> None:
    head = st.columns([3, 1])
    head[0].title(":material/monitor_heart: Status")
    theme.switcher(head[1])
    if msg := st.session_state.pop("reset_msg", None):
        st.success(msg[0], icon=":material/check:")
        for err in msg[1]:
            st.warning(err)
    status, model, system, reset = st.tabs(["Services", "Model", "System", "Reset"])
    with status:
        status_tab(health, API_URL)
    with model:
        model_tab()
    with system:
        system_tab()
    with reset:
        reset_tab()
