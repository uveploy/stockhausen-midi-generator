"""MIDI file writing utilities."""

from typing import List
import os

from midiutil import MIDIFile

from src.core.note import Note
from src.core.vibe import Vibe


class MIDIWriter:
    """Convert note sequences to MIDI files."""

    def __init__(self, vibe: Vibe, channel: int = 0, track: int = 0):
        """
        Initialize MIDI writer.

        Args:
            vibe: Vibe configuration (contains tempo, etc.)
            channel: MIDI channel (0-15)
            track: MIDI track number
        """
        self.vibe = vibe
        self.channel = channel
        self.track = track

    def write_midi(self, notes: List[Note], filename: str) -> None:
        """
        Write notes to MIDI file.

        Args:
            notes: List of Note objects to write
            filename: Output file path (.mid)
        """
        # Create MIDI object with 1 track
        midi = MIDIFile(1, file_format=1)
        midi.addTempo(self.track, 0, self.vibe.tempo)
        # Note: MIDIFile defaults to 4/4 time, no need to set explicitly

        # Write notes
        current_beat = 0.0
        for note in notes:
            # Handle pitch (MIDI doesn't natively support microtones)
            if note.microtonal_offset != 0:
                # For true microtonal support, we'd use pitch bending
                # For now, round to nearest semitone
                pitch = round(note.pitch_midi + note.microtonal_offset)
            else:
                pitch = note.pitch_midi

            # Ensure pitch is in valid MIDI range
            pitch = max(0, min(127, pitch))

            # Add note on/off events
            midi.addNote(
                self.track,
                self.channel,
                pitch,
                current_beat,
                note.duration_beats,
                note.velocity
            )

            current_beat += note.duration_beats

        # Ensure output directory exists
        output_dir = os.path.dirname(filename)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Write MIDI file
        try:
            with open(filename, 'wb') as output_file:
                midi.writeFile(output_file)
        except IOError as e:
            raise IOError(f"Failed to write MIDI file: {e}")
