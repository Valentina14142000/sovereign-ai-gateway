from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from app.security import PIIGuardrail

app = FastAPI(
    title="Enterprise Sovereign AI Gateway",
    description=(
        "Sovereign middleware proxy featuring automated PII redaction and audit"
        " logging."
    ),
    version="1.0.0",
)

guardrail = PIIGuardrail()


class PromptPayload(BaseModel):
  tenant_id: str
  prompt: str
  model_target: str = "local-secure-llm"


@app.post("/v1/gateway/chat")
async def process_sovereign_prompt(payload: PromptPayload):
  # 1. Run Governance & PII Shield
  sanitized_prompt, violations = guardrail.inspect_and_redact(payload.prompt)

  # 2. Audit Logging (Demonstrating compliance tracking)
  if violations:
    print(
        f"🛡️ [SECURITY AUDIT] Tenant {payload_tenant := payload.tenant_id}"
        f" triggered PII guardrails: {violations}"
    )
  else:
    print(f"✅ [SECURITY AUDIT] Clean prompt processed for {payload.tenant_id}")

  # 3. Proxy Mock / Execution Simulation
  # In a production environment, HTTPX would route sanitized_prompt to vLLM or a frontier API here.
  return {
      "tenant_id": payload.tenant_id,
      "status": "SUCCESS",
      "governance_action": (
          "PII_REDACTED" if violations else "PASSED_CLEAN"
      ),
      "detected_violations": violations,
      "sanitized_prompt": sanitized_prompt,
      "routed_to": payload.model_target,
  }