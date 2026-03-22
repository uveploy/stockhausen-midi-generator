"""Stockhausen-style MIDI composition generator."""

from .core import Vibe, GeneratorVibe, ScaleType, Note, CompositionGenerator
from .generators import SerialGenerator, AleatoricGenerator, ClusterGenerator
from .midi import MIDIWriter

__all__ = [
    "Vibe",
    "GeneratorVibe",
    "ScaleType",
    "Note",
    "CompositionGenerator",
    "SerialGenerator",
    "AleatoricGenerator",
    "ClusterGenerator",
    "MIDIWriter",
]
