from .hub import Hub


class Connection:
    def __init__(
            self,
            hub1: Hub,
            hub2: Hub,
            max_link_capacity: int | None = None
    ) -> None:
        self._hub1 = hub1
        self._hub2 = hub2
        if max_link_capacity is not None:
            self._max_link_capacity = max_link_capacity
        else:
            self._max_link_capacity = 1

    def get_hub1(self) -> Hub:
        return self._hub1

    def get_hub2(self) -> Hub:
        return self._hub2

    def get_max_link_capacity(self) -> int:
        return self._max_link_capacity
