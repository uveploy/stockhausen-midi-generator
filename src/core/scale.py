from typing import List
from .vibe import ScaleType


class Scale:
    """
    Manages pitch constraints and microtonal intervals.

    Ensures all generated pitches respect the selected scale type
    and maps any pitch to the nearest valid pitch.
    """

    def __init__(self, scale_type: ScaleType, root_midi: int = 60):
        """
        Initialize scale.

        Args:
            scale_type: Which scale system to use
            root_midi: MIDI pitch for root note (default C4=60)
        """
        self.scale_type = scale_type
        self.root = root_midi

    def constrain_to_scale(self, pitch_midi: int) -> int:
        """
        Map any pitch to the nearest valid pitch in the scale.

        Args:
            pitch_midi: Raw MIDI pitch (0-127)

        Returns:
            Constrained MIDI pitch valid for the scale (always integer)
        """
        if self.scale_type == ScaleType.CHROMATIC:
            # Chromatic: all 12 pitches are valid, no constraint needed
            return int(pitch_midi)

        elif self.scale_type == ScaleType.MICROTONAL_QUARTER:
            # Quarter-tones: snap to nearest semitone (MIDI is limited to semitones)
            # For true quarter-tone support, we'd need pitch bending
            return int(round(pitch_midi))

        elif self.scale_type == ScaleType.MICROTONAL_SIXTH:
            # Sixth-tones: snap to nearest semitone (MIDI limitation)
            return int(round(pitch_midi))

        return int(pitch_midi)

    def get_pitch_classes(self) -> List[int]:
        """
        Get valid pitch classes (0-11) for the scale.

        This is for chromatic-based scales. Returns pitch classes
        that can be transposed across octaves.

        Returns:
            List of pitch classes (semitones above root)
        """
        if self.scale_type == ScaleType.CHROMATIC:
            return list(range(12))  # All chromatic pitches
        elif self.scale_type == ScaleType.MICROTONAL_QUARTER:
            return list(range(24))  # 24 quarter-tones per octave
        elif self.scale_type == ScaleType.MICROTONAL_SIXTH:
            return list(range(36))  # 36 sixth-tones per octave
        return list(range(12))

    def generate_pitches_in_range(
        self, octave_start: int, octave_end: int
    ) -> List[int]:
        """
        Generate all valid MIDI pitches in an octave range.

        Args:
            octave_start: Starting octave (e.g., 3 for C3)
            octave_end: Ending octave (e.g., 6 for B6)

        Returns:
            List of valid MIDI pitches in the range
        """
        pitch_classes = self.get_pitch_classes()
        pitches = []

        for octave in range(octave_start, octave_end + 1):
            for pitch_class in pitch_classes:
                # For compatibility with MIDI, we use simplified representation
                # True microtones would use pitch bend
                if self.scale_type == ScaleType.CHROMATIC:
                    midi_pitch = pitch_class + (octave * 12)
                else:
                    # For microtonal: divide semitone into parts
                    midi_pitch = (pitch_class / len(pitch_classes)) + (octave * 12)

                if 0 <= midi_pitch <= 127:
                    pitches.append(int(midi_pitch))

        return list(set(pitches))  # Remove duplicates
