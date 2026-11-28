def _ensure_token(base_cfg, runtime):
    if base_cfg.auth_disabled or len(base_cfg.api_token) >= 24:
        return
    if not base_cfg.api_token:
        import secrets
        saved = runtime.db.get_setting("_auto_api_token")
        tok = saved if saved and len(saved) >= 24 else secrets.token_urlsafe(24)
        if tok != saved:
            runtime.db.set_setting("_auto_api_token", tok)
        base_cfg.api_token = tok
        print(f"\n[Velas] API_TOKEN gerado automaticamente (usa este no login): {tok}\n", flush=True)


_base = load()
_extra = extra_accounts(_base, os.environ.get("ACCOUNTS_JSON", ""))
if _extra:
    _base.account_id = "principal"  # os alertas passam a indicar de que conta vêm
RUNTIMES = {"principal": Runtime("principal", _base), **_extra}
_ensure_token(_base, RUNTIMES["principal"])
_cur = contextvars.ContextVar("conta", default="principal")