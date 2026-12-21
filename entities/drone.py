from .hub import Hub


class Drone:
    def __init__(
            self,
            starting_hub: Hub
    ) -> None:
        self._current_hub = starting_hub
        