from dataclasses import dataclass, field
from enum import Enum
from typing import List


class GeneratorVibe(Enum):
    """Composition techniques available."""
    SERIAL = "serial"
    ALEATORIC = "aleatoric"
    CLUSTER = "cluster"


class ScaleType(Enum):
    """Scale types for constraining pitches."""
    CHROMATIC = "chromatic"           # All 12 pitches
    MICROTONAL_QUARTER = "quarter"    # 24 pitches (quarter-tones)
    MICROTONAL_SIXTH = "sixth"        # 36 pitches (sixth-tones)


@dataclass
class Vibe:
    """
    Configuration object for MIDI composition generation.

    Defines all parameters that influence the output piece:
    technique, scale, tempo, duration, density, dynamics, etc.
    """
    vibe: GeneratorVibe                           # Which technique to use
    scale: ScaleType = ScaleType.CHROMATIC        # Pitch constraints
    tempo: int = 120                              # BPM (40-300 reasonable)
    duration_beats: int = 32                      # Total duration in beats
    density: float = 0.6                          # 0.0-1.0, notes per beat
    randomness: float = 0.3                       # 0.0-1.0, chaos/unpredictability
    seed: int = 42                                # For reproducibility

    # Dynamics
    velocity_min: int = 40                        # Minimum loudness
    velocity_max: int = 100                       # Maximum loudness

    # Registration (octave range)
    octave_range: tuple = (3, 6)                  # Which octaves to use (MIDI)

    # Serial-specific parameters
    serial_transformations: List[str] = field(
        default_factory=lambda: ["P"]
    )  # P/R/I/RI forms

    # Aleatoric-specific parameters
    pitch_bias: float = 0.5  # 0.0=low, 0.5=balanced, 1.0=high pitches

    # Cluster-specific parameters
    cluster_focal_pitches: List[int] = field(default_factory=list)
    cluster_spread: int = 5  # Semitones around focal pitch

    def __post_init__(self):
        """Validate vibe parameters."""
        if not 40 <= self.tempo <= 300:
            raise ValueError(f"Tempo must be 40-300 BPM, got {self.tempo}")
        if not 0 <= self.density <= 1.0:
            raise ValueError(f"Density must be 0.0-1.0, got {self.density}")
        if not 0 <= self.randomness <= 1.0:
            raise ValueError(f"Randomness must be 0.0-1.0, got {self.randomness}")
        if not 0 <= self.pitch_bias <= 1.0:
            raise ValueError(f"Pitch bias must be 0.0-1.0, got {self.pitch_bias}")
        if not 0 <= self.velocity_min <= 127 or not 0 <= self.velocity_max <= 127:
            raise ValueError(f"Velocities must be 0-127")
        if self.velocity_min > self.velocity_max:
            raise ValueError(f"velocity_min ({self.velocity_min}) > velocity_max ({self.velocity_max})")
        if self.duration_beats <= 0:
            raise ValueError(f"Duration must be positive, got {self.duration_beats}")
        if self.cluster_spread <= 0:
            raise ValueError(f"Cluster spread must be positive, got {self.cluster_spread}")
