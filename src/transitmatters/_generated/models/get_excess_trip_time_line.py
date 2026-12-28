from enum import StrEnum


class GetExcessTripTimeLine(StrEnum):
    LINE_BLUE = "line-blue"
    LINE_ORANGE = "line-orange"
    LINE_RED = "line-red"

    def __str__(self) -> str:
        return str(self.value)
