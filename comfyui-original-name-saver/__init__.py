try:
    from .original_name_saver import SaveImageAsOriginalName
except ImportError:
    from original_name_saver import SaveImageAsOriginalName


NODE_CLASS_MAPPINGS = {
    "SaveImageAsOriginalName": SaveImageAsOriginalName,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveImageAsOriginalName": "Save Image As Original Name",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
