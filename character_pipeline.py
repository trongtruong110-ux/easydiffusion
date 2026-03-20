import requests
import json
import time
import sys

# Easy Diffusion API configuration
BASE_URL = "http://localhost:9000"
RENDER_URL = f"{BASE_URL}/render"

def generate_scene(character_desc, scene_desc, common_params, task_id_list):
    """Generates a single image with character and scene description."""
    full_prompt = f"{character_desc}, {scene_desc}"

    payload = {
        **common_params,
        "prompt": full_prompt
    }

    try:
        response = requests.post(RENDER_URL, json=payload)
        response.raise_for_status()
        task_info = response.json()
        task_id = task_info.get("task")
        if task_id:
            task_id_list.append(task_id)
            print(f"Queued Task {task_id}: {scene_desc}")
            return task_id
    except requests.exceptions.RequestException as e:
        print(f"Error queuing task: {e}")
        return None

def wait_for_tasks(task_id_list):
    """Simple wait loop to check task status (optional)."""
    # For simplicity, we just print the stream URLs
    for tid in task_id_list:
        print(f"Monitor Task {tid}: {BASE_URL}/image/stream/{tid}")

if __name__ == "__main__":
    # 1. Define Character
    CHARACTER = "a young woman with short blue hair, wearing a red leather jacket"

    # 2. Define Scenes
    SCENES = [
        "walking in a rainy neon-lit street",
        "sitting in a futuristic cafe drinking coffee",
        "standing on a balcony overlooking a cyberpunk city",
        "running away from a shadowy figure in an alleyway",
        "looking at a holographic map in a dark room"
    ]

    # 3. Common Parameters (Crucial for Consistency)
    COMMON_PARAMS = {
        "seed": 42, # Fixed seed helps with consistency
        "num_outputs": 1,
        "num_inference_steps": 30,
        "guidance_scale": 7.5,
        "width": 512,
        "height": 512,
        "sampler_name": "euler_a",
        "use_stable_diffusion_model": "sd-v1-4",
        "negative_prompt": "blurry, distorted, low quality, extra limbs"
    }

    tasks = []
    print("Starting character consistency pipeline...")

    for scene in SCENES:
        generate_scene(CHARACTER, scene, COMMON_PARAMS, tasks)
        # Optional: Add small delay to avoid overwhelming the server
        time.sleep(0.5)

    print("\nAll scenes queued!")
    wait_for_tasks(tasks)
    print("\nNote: Images will be saved to your Easy Diffusion 'outputs' folder.")
