from dataclasses import dataclass
from enum import Enum


class NoteDuration(Enum):
    """Standard note durations in quarter-note beats."""
    WHOLE = 4.0
    HALF = 2.0
    QUARTER = 1.0
    EIGHTH = 0.5
    SIXTEENTH = 0.25
    THIRTYSECOND = 0.125


@dataclass
class Note:
    """Internal representation of a musical note."""
    pitch_midi: int              # 0-127 MIDI pitch
    duration_beats: float        # In quarter-note beats
    velocity: int                # 0-127 (loudness)
    microtonal_offset: float = 0.0  # -0.5 to 0.5 for microtonal intervals

    @property
    def frequency_hz(self) -> float:
        """Convert MIDI pitch to Hz (A4=440Hz standard)."""
        return 440 * (2 ** ((self.pitch_midi - 69) / 12))

    def __post_init__(self):
        """Validate note parameters."""
        if not 0 <= self.pitch_midi <= 127:
            raise ValueError(f"MIDI pitch must be 0-127, got {self.pitch_midi}")
        if not 0 <= self.velocity <= 127:
            raise ValueError(f"Velocity must be 0-127, got {self.velocity}")
        if self.duration_beats <= 0:
            raise ValueError(f"Duration must be positive, got {self.duration_beats}")
        if not -0.5 <= self.microtonal_offset <= 0.5:
            raise ValueError(f"Microtonal offset must be -0.5 to 0.5, got {self.microtonal_offset}")
