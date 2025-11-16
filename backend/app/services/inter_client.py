import os, httpx
INTER_API_BASE = os.getenv("INTER_API_BASE", "https://api.bancointer.com.br")
CLIENT_ID = os.getenv("INTER_CLIENT_ID", "")
CLIENT_SECRET = os.getenv("INTER_CLIENT_SECRET", "")

class InterClient:
    def __init__(self):
        self.base = INTER_API_BASE
        self.client_id = CLIENT_ID
        self.client_secret = CLIENT_SECRET
        self._token = None

    async def _get_token(self):
        # NOTE: This is a placeholder. The real Inter token flow requires registering an application.
        # Here we simulate getting a token from env or a simple endpoint.
        if self._token:
            return self._token
        token = os.getenv("INTER_ACCESS_TOKEN")
        if token:
            self._token = token
            return token
        # fallback: raise so user knows to configure
        raise Exception("Inter access token not configured. Set INTER_ACCESS_TOKEN in your env for dev or implement OAuth flow.")

    async def create_pix_cob(self, txid: str, amount: float, payer_name=None):
        token = await self._get_token()
        payload = {
            "txid": txid,
            "valor": {"original": f"{amount:.2f}"},
            "calendario": {"expiracao": 3600},
            "solicitacaoPagador": payer_name or "Pagamento"
        }
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
        async with httpx.AsyncClient() as client:
            # The real Inter endpoint: /pix/v1/cob/{txid} -> here we simulate by returning a structure
            # For real use, replace the next two lines with an actual HTTP call.
            # r = await client.put(f\"{self.base}/pix/v1/cob/{txid}\", json=payload, headers=headers)
            # r.raise_for_status(); return r.json()
            return { "txid": txid, "qrcode": "000201...FAKE_QR_CODE_FOR_DEV", "valor": f"{amount:.2f}" }