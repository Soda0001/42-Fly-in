from .hub import Hub


class Drone:
    def __init__(
            self,
            drone_id: int,
            current_hub: Hub
    ) -> None:
        self._drone_id = drone_id
        self._current_hub = current_hub

    def get_drone_id(self) -> int:
        return self._drone_id

    def get_current_hub(self) -> Hub:
        return self._current_hub

    def set_current_hub(self, current_hub: Hub) -> None:
        self._current_hub = current_hub

    def fly_to(self, hub_to_fly: Hub) -> None:
        self.set_current_hub(hub_to_fly)
