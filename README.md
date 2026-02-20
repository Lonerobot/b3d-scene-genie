# Scene Genie

A Blender addon providing scene tools and workflow utilities for efficient rendering and view layer management.

## Features

- **View Layer Management** - Easily create, switch between, and manage view layers
- **Render Crop Tools** - Store and retrieve render regions, create presets for quick access
- **Nuke Integration** - Generate Nuke transform nodes from render crop data
- **Batch Operations** - Set crop regions from selection and other automated operations

## Installation

1. Clone or download this repository
2. In Blender, go to `Edit > Preferences > Add-ons > Install`
3. Select the `addons/scene_genie` folder or the zip file containing it
4. Enable the "SceneGenie" addon in the add-ons list

## Usage

Once installed, the SceneGenie panel appears in the 3D View's properties sidebar (press `N` to toggle).

### View Layer Tools

- **Switch** - Quickly switch between available view layers
- **Add** - Create new view layers
- **Remove** - Delete selected view layers
- **Refresh** - Update view layer list

### Render Crop Tools

- **Store Crop** - Save current render region settings
- **Retrieve Crop** - Restore previously saved render crop
- **Save/Load Presets** - Save crop configurations to files for reuse across projects
- **Nuke Transform** - Generate Nuke transform nodes based on crop data

## Requirements

- Blender 4.5.0 or later

## Author

Pete.Addington

## Version

0.0.1
