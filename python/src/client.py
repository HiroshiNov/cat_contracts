import json, requests
class InferClient:
    def __init__(self, base_url, api_key):
        self.u = base_url.rstrip("/")
        self.h = {"Authorization": f"Bearer {api_key}"} if api_key else {}
    def infer_frames(self, jpg_bytes_list, meta:dict):
        files=[("frames",(f"f{i:04d}.jpg",b,"image/jpeg")) for i,b in enumerate(jpg_bytes_list)]
        data={"meta": json.dumps(meta)}
        r=requests.post(f"{self.u}/infer", files=files, data=data, headers=self.h, timeout=15)
        r.raise_for_status(); return r.json()
