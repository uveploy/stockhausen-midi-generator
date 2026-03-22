#!/usr/bin/env python3
"""
Stockhausen-Style MIDI Composition Generator

Generate algorithmic MIDI compositions inspired by Karlheinz Stockhausen
and early 20th-century avant-garde composers.

Usage:
    python generate_midi.py --vibe serial --tempo 120 --output composition.mid
    python generate_midi.py --vibe aleatoric --scale quarter --density 0.8
    python generate_midi.py --vibe cluster --tempo 80 --duration 64
"""

import argparse
import sys
from pathlib import Path

from src.core import Vibe, GeneratorVibe, ScaleType
from src.generators import SerialGenerator, AleatoricGenerator, ClusterGenerator
from src.midi import MIDIWriter


def main():
    """Main entry point for MIDI generation CLI."""
    parser = argparse.ArgumentParser(
        description="Generate Stockhausen-style MIDI compositions",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Simple serial composition
  python generate_midi.py --vibe serial --tempo 120

  # Aleatoric with quarter-tones
  python generate_midi.py --vibe aleatoric --scale quarter --density 0.8

  # Slow cluster texture
  python generate_midi.py --vibe cluster --tempo 80 --duration 64

  # Reproducible composition (same seed = same output)
  python generate_midi.py --vibe serial --seed 42 --output my_piece.mid
        """
    )

    # Technique selection
    parser.add_argument(
        "--vibe",
        choices=["serial", "aleatoric", "cluster"],
        default="serial",
        help="Composition technique (default: serial)"
    )

    # Scale selection
    parser.add_argument(
        "--scale",
        choices=["chromatic", "quarter", "sixth"],
        default="chromatic",
        help="Scale type for pitch constraints (default: chromatic)"
    )

    # Tempo
    parser.add_argument(
        "--tempo",
        type=int,
        default=120,
        help="Tempo in BPM (40-300, default: 120)"
    )

    # Duration
    parser.add_argument(
        "--duration",
        type=int,
        default=32,
        help="Duration in quarter-note beats (default: 32)"
    )

    # Density
    parser.add_argument(
        "--density",
        type=float,
        default=0.6,
        help="Note density 0.0-1.0 (default: 0.6)"
    )

    # Randomness
    parser.add_argument(
        "--randomness",
        type=float,
        default=0.3,
        help="Randomness/chaos level 0.0-1.0 (default: 0.3)"
    )

    # Pitch bias (for aleatoric)
    parser.add_argument(
        "--pitch-bias",
        type=float,
        default=0.5,
        help="Pitch bias 0.0-1.0 for aleatoric (0=low, 0.5=balanced, 1.0=high, default: 0.5)"
    )

    # Seed for reproducibility
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducibility (default: 42)"
    )

    # Output file
    parser.add_argument(
        "--output",
        default="output/composition.mid",
        help="Output MIDI file path (default: output/composition.mid)"
    )

    # Verbose
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Verbose output"
    )

    args = parser.parse_args()

    try:
        # Map CLI scale argument to ScaleType enum
        scale_map = {
            "chromatic": ScaleType.CHROMATIC,
            "quarter": ScaleType.MICROTONAL_QUARTER,
            "sixth": ScaleType.MICROTONAL_SIXTH,
        }

        # Create Vibe configuration
        vibe = Vibe(
            vibe=GeneratorVibe[args.vibe.upper()],
            scale=scale_map[args.scale],
            tempo=args.tempo,
            duration_beats=args.duration,
            density=args.density,
            randomness=args.randomness,
            seed=args.seed,
            pitch_bias=args.pitch_bias,
        )

        if args.verbose:
            print(f"🎼 Generating {args.vibe} composition...")
            print(f"   Tempo: {args.tempo} BPM")
            print(f"   Duration: {args.duration} beats")
            print(f"   Density: {args.density}")
            print(f"   Scale: {args.scale}")
            print(f"   Seed: {args.seed}")

        # Select and instantiate generator
        generators = {
            GeneratorVibe.SERIAL: SerialGenerator,
            GeneratorVibe.ALEATORIC: AleatoricGenerator,
            GeneratorVibe.CLUSTER: ClusterGenerator,
        }

        generator_class = generators[vibe.vibe]
        generator = generator_class(vibe)

        # Generate notes
        notes = generator.generate()

        if args.verbose:
            print(f"   Generated {len(notes)} notes")

        # Write MIDI
        writer = MIDIWriter(vibe)
        writer.write_midi(notes, args.output)

        if args.verbose:
            print(f"✅ Saved to: {args.output}")
        else:
            print(f"Generated {len(notes)} notes to {args.output}")

        return 0

    except ValueError as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
