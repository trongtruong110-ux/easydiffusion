# Easy Diffusion API Examples

All examples assume Easy Diffusion is running on `http://localhost:9000`.

## 1. Minimal Text-to-Image (curl)
```bash
curl -X POST "http://localhost:9000/render" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "a futuristic city", "num_outputs": 1}'
```

## 2. Text-to-Image with All Options (Python)
```python
import requests
import json

url = "http://localhost:9000/render"
data = {
    "prompt": "a cute cat wearing a hat",
    "negative_prompt": "blurry, low quality",
    "seed": 12345,
    "width": 512,
    "height": 512,
    "num_outputs": 1,
    "num_inference_steps": 30,
    "guidance_scale": 8.0,
    "sampler_name": "euler_a",
    "use_stable_diffusion_model": "sd-v1-4",
    "output_format": "png"
}
response = requests.post(url, json=data)
print(response.json())
```

## 3. Multiple Output Images
```bash
curl -X POST "http://localhost:9000/render" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "portrait of a wizard", "num_outputs": 4}'
```

## 4. Upscaling (RealESRGAN)
```bash
curl -X POST "http://localhost:9000/render" \
     -H "Content-Type: application/json" \
     -d '{
       "prompt": "mountains at sunrise",
       "use_upscale": "RealESRGAN_x4plus",
       "upscale_amount": 4
     }'
```

## 5. Face Correction (GFPGAN)
```bash
curl -X POST "http://localhost:9000/render" \
     -H "Content-Type: application/json" \
     -d '{
       "prompt": "close-up portrait of a woman",
       "use_face_correction": "GFPGANv1.3"
     }'
```

## 6. Image-to-Image (Python with Base64)
```python
import requests
import base64

with open("input.jpg", "rb") as f:
    img_b64 = base64.b64encode(f.read()).decode()

url = "http://localhost:9000/render"
data = {
    "prompt": "oil painting style",
    "init_image": f"data:image/jpeg;base64,{img_b64}",
    "prompt_strength": 0.6
}
response = requests.post(url, json=data)
print(response.json())
```

## 7. Change Sampler and Quality Steps
```bash
curl -X POST "http://localhost:9000/render" \
     -H "Content-Type: application/json" \
     -d '{
       "prompt": "cyberpunk forest",
       "sampler_name": "ddim",
       "num_inference_steps": 80
     }'
```

## 8. Check Active Models (curl)
```bash
curl -G "http://localhost:9000/get/models"
```

## 9. Check Server Status
```bash
curl -G "http://localhost:9000/ping"
```

## 10. Streaming Results (Python Example)
```python
import requests
import json

url = "http://localhost:9000/render"
data = {"prompt": "a tiny house in a bottle", "num_outputs": 1}

# 1. Post task
render_res = requests.post(url, json=data).json()
task_id = render_res["task"]

# 2. Stream results
stream_url = f"http://localhost:9000/image/stream/{task_id}"
response = requests.get(stream_url, stream=True)

for line in response.iter_lines():
    if line:
        decoded_line = line.decode('utf-8')
        # This will print progress updates and then the final image data
        print(decoded_line[:100], "...")
```
