"""Serial/12-tone composition generator using Stockhausen techniques."""

import random
from typing import List

from src.core.generator import CompositionGenerator
from src.core.note import Note
from src.core.vibe import Vibe


class SerialGenerator(CompositionGenerator):
    """
    Generates compositions using 12-tone serial technique.

    Implements standard serial techniques:
    - P (Prime): Original tone row
    - R (Retrograde): Row played backwards
    - I (Inversion): Row mirrored upside-down
    - RI (Retrograde-Inversion): Both transformations applied

    This creates systematic, organized compositions typical of Stockhausen's
    early serial works.
    """

    def __init__(self, vibe: Vibe):
        """Initialize serial generator with base tone row."""
        super().__init__(vibe)
        self.tone_row = self._generate_tone_row()

    def _generate_tone_row(self) -> List[int]:
        """
        Generate random 12-tone row.

        A tone row is a permutation of all 12 chromatic pitch classes (0-11).

        Returns:
            List of 12 unique pitch classes
        """
        row = list(range(12))
        random.shuffle(row)
        return row

    def _apply_transformation(self, row: List[int], transform: str) -> List[int]:
        """
        Apply serial transformation to tone row.

        Args:
            row: Original tone row (pitch classes 0-11)
            transform: Transformation type: "P", "R", "I", or "RI"

        Returns:
            Transformed tone row
        """
        if transform == "P":
            # Prime: no transformation
            return row
        elif transform == "R":
            # Retrograde: reverse the row
            return row[::-1]
        elif transform == "I":
            # Inversion: mirror around 0 (subtract each pitch from root)
            return [(-p) % 12 for p in row]
        elif transform == "RI":
            # Retrograde-Inversion: both R and I
            inverted = [(-p) % 12 for p in row]
            return inverted[::-1]
        else:
            raise ValueError(f"Unknown transformation: {transform}")

    def _octave_displacement(self, pitch_class: int, beat_index: int) -> int:
        """
        Apply octave displacement to create registral contour.

        Octave displacement prevents monotony by varying the register
        of each note across octaves while maintaining row integrity.

        Args:
            pitch_class: Pitch class (0-11)
            beat_index: Index in sequence (used for pseudo-random selection)

        Returns:
            Full MIDI pitch (0-127)
        """
        octave_start, octave_end = self.vibe.octave_range
        num_octaves = octave_end - octave_start + 1

        # Use beat index to determine octave in a pseudo-random but consistent way
        # This creates patterns without being fully predictable
        octave_offset = (beat_index * 3) % num_octaves  # 3 is arbitrary step
        octave = octave_start + octave_offset

        return pitch_class + (octave * 12)

    def generate(self) -> List[Note]:
        """
        Generate serial composition.

        Creates a composition by cycling through tone rows with specified
        transformations, applying octave displacement and varied rhythms.

        Returns:
            List of Note objects representing the composition
        """
        notes = []
        beat = 0.0
        note_index = 0

        # Cycle through specified transformations
        transformations = self.vibe.serial_transformations
        if not transformations:
            transformations = ["P"]

        while beat < self.vibe.duration_beats:
            # Get next transformation (cycle if needed)
            transform = transformations[note_index % len(transformations)]
            row = self._apply_transformation(self.tone_row, transform)

            # Generate a note for each pitch in the row
            for pitch_class in row:
                if beat >= self.vibe.duration_beats:
                    break

                # Apply octave displacement
                midi_pitch = self._octave_displacement(pitch_class, len(notes))

                # Ensure within valid MIDI range
                if midi_pitch < 0 or midi_pitch > 127:
                    midi_pitch = (pitch_class % 12) + (
                        self.vibe.octave_range[0] * 12
                    )

                # Constrain to scale
                midi_pitch = self.scale.constrain_to_scale(midi_pitch)

                # Duration: mix of quarters, eighths (Stockhausen-like rhythm)
                # Mostly quarter notes with occasional shorter durations
                r = random.random()
                if r < 0.6:
                    duration = 1.0  # Quarter note
                elif r < 0.85:
                    duration = 0.5  # Eighth note
                else:
                    duration = 2.0  # Half note

                # Velocity: we'll apply dynamics later
                velocity = random.randint(
                    self.vibe.velocity_min, self.vibe.velocity_max
                )

                notes.append(
                    Note(midi_pitch, duration, velocity)
                )

                beat += duration
                note_index += 1

        # Apply musicality enhancements
        notes = self._add_dynamics(notes)
        notes = self._ensure_musicality(notes)

        return notes
