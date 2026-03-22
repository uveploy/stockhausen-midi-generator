from abc import ABC, abstractmethod
from typing import List
import random
import numpy as np

from .note import Note
from .vibe import Vibe
from .scale import Scale


class CompositionGenerator(ABC):
    """
    Abstract base class for all composition generation techniques.

    All generators must implement the generate() method and inherit
    shared utilities for dynamics, musicality, and scale handling.
    """

    def __init__(self, vibe: Vibe):
        """
        Initialize generator with vibe configuration.

        Args:
            vibe: Vibe configuration object with all parameters
        """
        self.vibe = vibe
        self.notes: List[Note] = []

        # Set random seed for reproducibility
        random.seed(vibe.seed)
        np.random.seed(vibe.seed)

        # Initialize scale
        self.scale = Scale(vibe.scale)

    @abstractmethod
    def generate(self) -> List[Note]:
        """
        Generate note sequence. Must be implemented by subclasses.

        Returns:
            List of Note objects representing the composition
        """
        pass

    def _add_dynamics(self, notes: List[Note]) -> List[Note]:
        """
        Apply velocity variation to avoid mechanical sound.

        Post-processes velocity values with gradients, random variation,
        and expression-like curves based on the generator type.

        Args:
            notes: List of notes with basic velocities

        Returns:
            Notes with refined dynamics
        """
        if not notes:
            return notes

        # Apply gentle crescendo/diminuendo curve
        for i, note in enumerate(notes):
            progress = i / len(notes)  # 0.0 to 1.0

            # Gentle curve: start soft, peak mid, end soft
            curve_factor = np.sin(progress * np.pi)  # Sine envelope

            # Random variation to avoid perfect predictability
            random_variation = random.uniform(-0.1, 0.1)

            # Combine with base velocity
            velocity_range = self.vibe.velocity_max - self.vibe.velocity_min
            new_velocity = int(
                self.vibe.velocity_min
                + velocity_range * (0.5 + curve_factor * 0.3 + random_variation)
            )

            # Clamp to valid range
            new_velocity = np.clip(new_velocity, self.vibe.velocity_min, self.vibe.velocity_max)
            note.velocity = new_velocity

        return notes

    def _ensure_musicality(self, notes: List[Note]) -> List[Note]:
        """
        Post-process to ensure output sounds intentional and musical.

        Prevents issues like:
        - Too many consecutive identical durations (monotony)
        - Extreme velocity jumps
        - Excessive silence or continuity

        Args:
            notes: List of notes to process

        Returns:
            Refined notes with improved musicality
        """
        if len(notes) < 3:
            return notes

        # Vary note durations if too similar (prevent mechanical sound)
        for i in range(len(notes) - 2):
            if (notes[i].duration_beats == notes[i + 1].duration_beats ==
                notes[i + 2].duration_beats):
                # Vary the middle note's duration by ±20%
                variation = random.uniform(0.8, 1.2)
                notes[i + 1].duration_beats *= variation

        # Ensure velocity doesn't jump too dramatically
        for i in range(1, len(notes)):
            velocity_diff = abs(notes[i].velocity - notes[i - 1].velocity)
            max_jump = (self.vibe.velocity_max - self.vibe.velocity_min) * 0.3

            if velocity_diff > max_jump:
                # Smooth extreme jumps
                target_velocity = int(
                    (notes[i].velocity + notes[i - 1].velocity) / 2
                )
                notes[i].velocity = target_velocity

        return notes

    def _get_random_pitch_in_octave(self) -> int:
        """
        Get a random pitch within the specified octave range.

        Returns:
            Random MIDI pitch in octave_range
        """
        octave_start, octave_end = self.vibe.octave_range
        octave = random.randint(octave_start, octave_end)
        pitch_class = random.randint(0, 11)
        return pitch_class + (octave * 12)

    def _get_random_duration(self, weighted_to_short: bool = False) -> float:
        """
        Get a random note duration.

        Args:
            weighted_to_short: If True, bias toward shorter durations (for aleatoric/cluster)

        Returns:
            Duration in beats
        """
        if weighted_to_short:
            # Weighted toward shorter durations (16th, 32nd notes)
            r = random.random()
            if r < 0.5:
                return 0.25  # 16th note
            elif r < 0.8:
                return 0.5   # 8th note
            else:
                return 1.0   # Quarter note
        else:
            # Balanced distribution
            r = random.random()
            if r < 0.4:
                return 0.5   # 8th note
            elif r < 0.8:
                return 1.0   # Quarter note
            else:
                return 2.0   # Half note
