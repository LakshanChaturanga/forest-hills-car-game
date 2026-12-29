# Forest Hills
Created by Lakshan Chaturanga

## Get the Windows installer (no tools needed on your PC)
1. Create a GitHub repository.
2. Unzip, then upload ALL files, including the hidden `.github` folder (GitHub Desktop is easiest; drag-and-drop on the website may skip `.github`).
3. Open the Actions tab and wait for "Build Windows installer" to finish (green tick).
4. Open that run and download "ForestHills-Setup" under Artifacts. Unzip and run it.
   The installer adds a **Forest Hills** desktop icon using your logo.

Windows may warn about an unknown publisher because the installer is not signed.

## Run locally
`npm install` then `npm start`

## Controls
Arrow keys or WASD (switch in menu) · X nitrous · Space handbrake · R back to track · Esc menu · O ambient occlusion on/off · K water reflections on/off

## Tools
`tools/bake_pbr.py` bakes PBR textures in Blender: `blender --background --python tools/bake_pbr.py -- dirt` (output goes to `assets/textures/`).
