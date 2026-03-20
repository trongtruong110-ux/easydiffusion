# Character Consistency Pipeline Guide

This guide explains how to use the automated `character_pipeline.py` script to generate a sequence of images featuring the same character across different scenes.

## Prerequisites
- **Easy Diffusion** must be running on `http://localhost:9000`.
- **Python** with the `requests` library installed (`pip install requests`).

## Usage
1. Open `character_pipeline.py`.
2. Edit the `CHARACTER` variable to describe your character.
3. Edit the `SCENES` list to describe the different actions or settings.
4. Set a fixed `seed` in `COMMON_PARAMS` (e.g., `"seed": 42`). A fixed seed helps maintain facial features and clothing style across generations.
5. Run the script:
   ```bash
   python character_pipeline.py
   ```

## Tips for Consistency
- **Fixed Seed:** Using the same seed is the easiest way to keep features similar, though the scene might still change significantly.
- **Specific Descriptions:** Be very detailed in your `CHARACTER` description (e.g., "short blue hair, wearing a red leather jacket, amber eyes").
- **LoRA and Embeddings:** For even better consistency, train a LoRA or use a Textual Inversion embedding for your character, then include it in the `COMMON_PARAMS` or the `CHARACTER` prompt (e.g., `<lora:my_character:1.0>`).
- **ControlNet:** If you need specific poses, you can add ControlNet parameters to the `COMMON_PARAMS` in the script.

## Example Scenes in the Script:
1. "walking in a rainy neon-lit street"
2. "sitting in a futuristic cafe drinking coffee"
3. "standing on a balcony overlooking a cyberpunk city"
...and more.
