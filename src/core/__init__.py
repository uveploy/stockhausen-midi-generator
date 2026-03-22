"""Core data structures and base classes for composition generation."""

from .note import Note, NoteDuration
from .vibe import Vibe, GeneratorVibe, ScaleType
from .scale import Scale
from .generator import CompositionGenerator

__all__ = [
    "Note",
    "NoteDuration",
    "Vibe",
    "GeneratorVibe",
    "ScaleType",
    "Scale",
    "CompositionGenerator",
]
