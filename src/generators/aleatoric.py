"""Aleatoric/probabilistic composition generator."""

import random
import numpy as np
from typing import List

from src.core.generator import CompositionGenerator
from src.core.note import Note
from src.core.vibe import Vibe


class AleatoricGenerator(CompositionGenerator):
    """
    Generates compositions using controlled randomness.

    Implements aleatoric techniques with controlled constraints:
    - Probability-based pitch selection
    - Density-based note rate
    - Pitch bias for registral preference
    - Organic but bounded unpredictability

    Creates pieces that sound spontaneous while maintaining coherence,
    influenced by Stockhausen's works like Aleatorics and Gesang der Jünglinge.
    """

    def __init__(self, vibe: Vibe):
        """Initialize aleatoric generator with pitch weights."""
        super().__init__(vibe)
        self.pitch_weights = self._calculate_pitch_weights()

    def _calculate_pitch_weights(self) -> np.ndarray:
        """
        Calculate probability weights for each pitch class.

        Pitch bias affects the distribution:
        - 0.0 = strong bias toward lower pitches
        - 0.5 = uniform distribution (unbiased)
        - 1.0 = strong bias toward higher pitches

        Returns:
            Normalized probability weights for 12 pitch classes
        """
        pitch_classes = 12
        pitches = np.arange(pitch_classes)

        # Create weighting based on pitch_bias using exponential curve
        if self.vibe.pitch_bias == 0.5:
            # Uniform distribution
            weights = np.ones(pitch_classes)
        else:
            # Use exponential bias to ensure all weights stay positive
            # Bias factor: >0.5 favors higher pitches, <0.5 favors lower
            bias_strength = (self.vibe.pitch_bias - 0.5) * 2  # Range: -1 to 1

            # Exponential weighting (always positive)
            # Lower pitch_bias = lower pitches weighted higher
            weights = np.exp(bias_strength * pitches / pitch_classes)

        # Normalize to probabilities
        weights = weights / np.sum(weights)
        return weights

    def _generate_next_note(self, current_beat: float) -> Note:
        """
        Generate a single note based on aleatoric principles.

        Args:
            current_beat: Current position in composition (for context)

        Returns:
            Randomly generated Note
        """
        # Choose pitch probabilistically based on weights
        pitch_class = np.random.choice(12, p=self.pitch_weights)

        # Choose octave within range
        octave_start, octave_end = self.vibe.octave_range
        octave = random.randint(octave_start, octave_end)
        midi_pitch = pitch_class + (octave * 12)

        # Constrain to scale
        midi_pitch = self.scale.constrain_to_scale(midi_pitch)

        # Duration: skewed toward shorter durations (aleatoric tendency)
        r = random.random()
        if r < 0.5:
            duration = 0.25  # 16th note
        elif r < 0.8:
            duration = 0.5   # 8th note
        else:
            duration = 1.0   # Quarter note

        # Velocity: normally distributed around middle (Gaussian bell curve)
        mean_velocity = (self.vibe.velocity_min + self.vibe.velocity_max) / 2
        std_dev = (self.vibe.velocity_max - self.vibe.velocity_min) / 4

        velocity = int(np.random.normal(mean_velocity, std_dev))
        velocity = max(self.vibe.velocity_min, min(self.vibe.velocity_max, velocity))

        return Note(midi_pitch, duration, velocity)

    def generate(self) -> List[Note]:
        """
        Generate aleatoric composition.

        Uses density to control note rate: density = probability
        of adding a note at each step.

        Returns:
            List of Note objects representing the composition
        """
        notes = []
        beat = 0.0
        step_size = 0.25  # 16th note steps for fine control

        while beat < self.vibe.duration_beats:
            # Decide whether to add note based on density
            if random.random() < self.vibe.density:
                # Add a note
                note = self._generate_next_note(beat)
                notes.append(note)
                beat += note.duration_beats
            else:
                # Rest/silence
                beat += step_size

        # Apply musicality enhancements
        notes = self._add_dynamics(notes)
        notes = self._ensure_musicality(notes)

        return notes
