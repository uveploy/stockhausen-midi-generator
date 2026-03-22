"""Cluster/Gruppen composition generator."""

import random
import numpy as np
from typing import List

from src.core.generator import CompositionGenerator
from src.core.note import Note
from src.core.vibe import Vibe


class ClusterGenerator(CompositionGenerator):
    """
    Generates dense clusters of pitches (Gruppen-style technique).

    Implements cluster techniques inspired by Stockhausen's Gruppen:
    - Focal pitches (cluster centers)
    - Dense pitch collections around foci
    - Granular textural quality
    - Varied cluster sizes and intensities

    Creates textural, orchestral-like compositions from pitch clouds.
    """

    def __init__(self, vibe: Vibe):
        """Initialize cluster generator with focal pitches."""
        super().__init__(vibe)
        self.focal_pitches = self._determine_focal_pitches()

    def _determine_focal_pitches(self) -> List[int]:
        """
        Determine focal pitches (cluster centers).

        Focal pitches define the "centers" of clusters. If not specified
        in vibe, generates a spread across the octave.

        Returns:
            List of MIDI pitches to use as cluster centers
        """
        if self.vibe.cluster_focal_pitches:
            return self.vibe.cluster_focal_pitches

        # Generate default focal pitches spread across octave
        # Using musically interesting intervals (perfect fifth, minor third, etc.)
        octave_start, octave_end = self.vibe.octave_range
        middle_octave = octave_start + (octave_end - octave_start) // 2

        pitch_classes = [0, 5, 7, 10]  # C, F, G, Bb - spread across octave
        return [pc + (middle_octave * 12) for pc in pitch_classes]

    def _generate_cluster_around_pitch(self, focal_pitch: int) -> List[Note]:
        """
        Generate a cluster of notes around a focal pitch.

        Args:
            focal_pitch: Center MIDI pitch for the cluster

        Returns:
            List of Note objects forming a cluster
        """
        cluster = []

        # Cluster size based on density
        cluster_size = int(self.vibe.density * 20)  # 0-20 notes per cluster
        cluster_size = max(1, cluster_size)  # At least 1 note

        for _ in range(cluster_size):
            # Spread around focal pitch (within cluster_spread semitones)
            spread = random.randint(
                -self.vibe.cluster_spread,
                self.vibe.cluster_spread
            )
            midi_pitch = focal_pitch + spread
            midi_pitch = np.clip(midi_pitch, 0, 127)
            midi_pitch = self.scale.constrain_to_scale(midi_pitch)

            # Very short durations for granular effect
            r = random.random()
            if r < 0.5:
                duration = 0.125  # 32nd note
            elif r < 0.8:
                duration = 0.25   # 16th note
            else:
                duration = 0.5    # 8th note

            # Dynamics: vary within cluster but biased to mid-range
            velocity = random.randint(
                self.vibe.velocity_min + 10,
                self.vibe.velocity_max - 10
            )

            cluster.append(Note(midi_pitch, duration, velocity))

        return cluster

    def generate(self) -> List[Note]:
        """
        Generate cluster-based composition.

        Creates a piece composed of multiple clusters, each centered
        on a focal pitch with notes spreading around it.

        Returns:
            List of Note objects representing the composition
        """
        notes = []
        beat = 0.0
        cluster_index = 0

        while beat < self.vibe.duration_beats:
            # Select next focal pitch (cycle through them)
            focal_pitch = self.focal_pitches[cluster_index % len(self.focal_pitches)]

            # Generate a cluster
            cluster = self._generate_cluster_around_pitch(focal_pitch)

            # Add cluster to composition
            for note in cluster:
                if beat >= self.vibe.duration_beats:
                    break
                notes.append(note)
                beat += note.duration_beats

            cluster_index += 1

        # Apply musicality enhancements
        notes = self._add_dynamics(notes)
        notes = self._ensure_musicality(notes)

        return notes
