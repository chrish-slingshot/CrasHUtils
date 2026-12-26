import os
import random

TAG_PREFIX = "[clothes_and_accessories]"


def _tag_lists_dir():
    extension_path = os.path.normpath(os.path.dirname(os.path.dirname(__file__)))
    return os.path.join(extension_path, "tag_lists")


def _get_tag_list_files():
    tag_lists_dir = _tag_lists_dir()
    if not os.path.isdir(tag_lists_dir):
        return ["(no tag lists found)"]

    files = sorted(
        name
        for name in os.listdir(tag_lists_dir)
        if os.path.isfile(os.path.join(tag_lists_dir, name)) and name.lower().endswith(".txt")
    )
    return files or ["(no tag lists found)"]


class RandomTagPicker:
    """Load tags from a text file and output a random comma-separated selection."""

    NAME = "RandomTagPicker"

    @classmethod
    def INPUT_TYPES(cls):
        tag_list_files = _get_tag_list_files()
        return {
            "required": {
                "tag_list": (
                    tag_list_files,
                    {
                        "default": tag_list_files[0],
                        "tooltip": "Tag list file from the CrasHUtils/tag_lists folder",
                    },
                ),
                "tag_count": (
                    "INT",
                    {
                        "default": 3,
                        "min": 1,
                        "max": 100,
                        "tooltip": "Number of tags to randomly select from the file",
                    },
                ),
                "seed": (
                    "INT",
                    {
                        "default": 0,
                        "min": 0,
                        "max": 0xFFFFFFFFFFFFFFFF,
                        "tooltip": "Seed for reproducible random tag selection",
                    },
                ),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("tags",)
    FUNCTION = "pick_tags"
    CATEGORY = "CrasH Utils/Prompt"
    DESCRIPTION = "Load tags from a file and output a random comma-separated selection."

    @staticmethod
    def _resolve_tag_list_path(tag_list):
        if tag_list == "(no tag lists found)":
            raise FileNotFoundError(
                f"No tag list files found in {_tag_lists_dir()}. Add .txt files to that folder."
            )
        return os.path.join(_tag_lists_dir(), tag_list)

    @staticmethod
    def _load_tags(file_path):
        if not file_path or not os.path.isfile(file_path):
            raise FileNotFoundError(f"Tag file not found: {file_path}")

        tags = []
        with open(file_path, "r", encoding="utf-8-sig") as handle:
            for line in handle:
                line = line.strip()
                if not line.startswith(TAG_PREFIX):
                    continue

                tag = line[len(TAG_PREFIX) :].strip()
                if tag:
                    tags.append(tag)

        return tags

    def pick_tags(self, tag_list, tag_count, seed):
        file_path = self._resolve_tag_list_path(tag_list)
        tags = self._load_tags(file_path)
        if not tags:
            return ("",)

        rng = random.Random(seed)
        count = min(tag_count, len(tags))
        selected = rng.sample(tags, count)
        return (", ".join(selected),)
