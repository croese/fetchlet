from collections.abc import Callable


class ObjectMapper:
    def __init__(self, mapping: dict):
        self.mapping = mapping

    def __call__(self, obj: dict) -> dict:
        return {k: self.mapping.get(k, lambda x: x)(v) for k, v in obj.items()}


class ListMapper:
    def __init__(self, item_mapper: Callable):
        self.item_mapper = item_mapper

    def __call__(self, items: list) -> list:
        return [self.item_mapper(item) for item in items]
