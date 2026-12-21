"""Minimal ComfyUI API client. A workflow JSON must be exported from ComfyUI.""" 
import json
import os
import urllib.request
import urllib.error

class ComfyUIProvider:
    def __init__(self, base_url=None, client_id="cinema-genesis"):
        self.base_url=(base_url or os.getenv("COMFYUI_URL","http://127.0.0.1:8188")).rstrip("/")
        self.client_id=client_id

    def submit(self, workflow):
        """Queue an exported ComfyUI API-format workflow; returns its prompt id."""
        if not isinstance(workflow, dict) or not workflow:
            raise ValueError("workflow must be a non-empty ComfyUI API-format object")
        payload=json.dumps({"prompt":workflow,"client_id":self.client_id}).encode()
        request=urllib.request.Request(self.base_url+"/prompt",data=payload,
            headers={"Content-Type":"application/json"},method="POST")
        try:
            with urllib.request.urlopen(request,timeout=30) as response:
                result=json.loads(response.read().decode())
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Could not reach ComfyUI at {self.base_url}: {exc}") from exc
        if "prompt_id" not in result:
            raise RuntimeError(f"ComfyUI did not return prompt_id: {result}")
        return {"provider":"comfyui","status":"queued","prompt_id":result["prompt_id"]}

    def history(self,prompt_id):
        request=urllib.request.Request(f"{self.base_url}/history/{prompt_id}")
        try:
            with urllib.request.urlopen(request,timeout=30) as response:
                return json.loads(response.read().decode())
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Could not read ComfyUI history: {exc}") from exc
