# ComfyUI Original Name Saver

Save images from a ComfyUI batch loop using the matching source image name.

This custom output node is intended for workflows where a `For循环` / loop node loads
one source image at a time, edits it, and saves one output for each original image.
Instead of saving files like `ComfyUI_00001_.png`, it saves files such as:

```text
DSC07194.jpg -> DSC07194.png
1.jpg       -> 1.png
```

## Installation

Copy this folder into your ComfyUI custom nodes directory:

```text
ComfyUI/custom_nodes/comfyui-original-name-saver
```

Restart ComfyUI. The node will appear as:

```text
image/save -> Save Image As Original Name
```

## Workflow Wiring

Use `Save Image As Original Name` instead of the built-in `SaveImage` node.

Connect it like this:

| Input | Value |
| --- | --- |
| `images` | The edited image output you previously sent to `SaveImage.images` |
| `source_folder` | The same folder used by your batch image loader |
| `index` | The `索引` output from Easy-Use `For循环-开始` |
| `skip_first` | Match the batch loader's skip value; default `0` |
| `interval` | Match the batch loader's interval value; default `1` |
| `index_base` | Use `0-based` for Easy-Use loop indexes unless your loop starts at `1` |
| `output_subfolder` | Folder under ComfyUI `output`, default `original_name_outputs` |
| `output_format` | `png`, `jpg`, `jpeg`, or `webp`; default `png` |
| `collision_policy` | `suffix`, `overwrite`, or `error`; default `suffix` |

For the workflow shown in the screenshots:

1. Keep your image batch loader pointed at the original image folder.
2. Connect `For循环-开始` -> `索引` to this node's `index`.
3. Connect the final decoded/upscaled image to this node's `images`.
4. Set `source_folder` to the same folder path used by the batch loader.
5. Leave `skip_first=0`, `interval=1`, and `index_base=0-based` unless the loader settings differ.

## Naming Rules

Source files are read from `source_folder`, filtered to common image extensions, and
sorted with natural ordering:

```text
1.jpg, 2.jpg, 10.jpg
```

The mapping is:

```text
source_files[skip_first + normalized_index * interval]
```

If the output file already exists and `collision_policy=suffix`, the node does not
overwrite it. It writes the next safe filename:

```text
DSC07194.png
DSC07194_002.png
DSC07194_003.png
```

`output_subfolder` is always resolved inside ComfyUI's output directory. Absolute
paths and `..` path traversal are rejected.

## Tests

From this repository root:

```powershell
python -m unittest discover -s .\comfyui-original-name-saver\tests
```
