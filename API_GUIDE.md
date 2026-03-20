# Easy Diffusion API Guide

Easy Diffusion provides a REST API via FastAPI. By default, the server runs on `http://localhost:9000`.

## Base URL
`http://localhost:9000`

## Core Endpoints

### 1. Server Status
- **URL:** `/ping`
- **Method:** `GET`
- **Description:** Returns the server state, active devices, and optionally task statuses for a session.
- **Query Params:** `session_id` (optional)

### 2. Get Models
- **URL:** `/get/models`
- **Method:** `GET`
- **Description:** Lists all available models (Stable Diffusion, VAE, LoRA, etc.).

### 3. Generate Image
- **URL:** `/render`
- **Method:** `POST`
- **Description:** Enqueues an image generation task.
- **Request Body:** JSON object (see Parameters below).
- **Response:** JSON containing `task_id` and a `stream` URL.

### 4. Progress and Result Stream
- **URL:** `/image/stream/{task_id}`
- **Method:** `GET`
- **Description:** A streaming endpoint that sends progress updates and the final base64-encoded images.

### 5. Stop Task
- **URL:** `/image/stop?task={task_id}`
- **Method:** `GET`
- **Description:** Cancels the specified task.

---

## Render Parameters

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `prompt` | string | "" | The main description. |
| `negative_prompt` | string | "" | Things to exclude. |
| `seed` | int | random | Random seed. |
| `width` | int | 512 | Image width. |
| `height` | int | 512 | Image height. |
| `num_outputs` | int | 1 | Number of images to generate. |
| `num_inference_steps`| int | 50 | Quality steps. |
| `guidance_scale` | float | 7.5 | Prompt adherence. |
| `sampler_name` | string | "euler_a" | Sampler (e.g., `euler_a`, `ddim`, `dpm2`). |
| `use_stable_diffusion_model` | string | "sd-v1-4" | Model filename. |
| `init_image` | string | null | Base64 string for Img2Img. |
| `prompt_strength` | float | 0.8 | Img2Img change strength (0.0 to 1.0). |
| `use_face_correction` | string | null | e.g., "GFPGANv1.3". |
| `use_upscale` | string | null | e.g., "RealESRGAN_x4plus". |
| `output_format` | string | "jpeg" | "jpeg", "png", or "webp". |

---

## Task Workflow
1. Call `POST /render` with your parameters.
2. Capture the `task` ID from the response.
3. Listen to `GET /image/stream/{task_id}` for progress and the final base64 image data.
