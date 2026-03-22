# Stockhausen-Style MIDI Composition Generator

An algorithmic MIDI composition engine inspired by Karlheinz Stockhausen and early 20th-century avant-garde composers. Generate sophisticated electronic compositions with customizable parameters.

## Installation

```bash
# Clone repository
cd /Users/victor/Documents/GIT

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

```bash
# Generate a simple serial composition
python generate_midi.py

# Listen to it in your DAW (FL Studio, Ableton, Logic, etc.)
# Default output location: output/composition.mid
```

## Usage

### Basic Commands

```bash
# Serial/12-tone composition (deterministic, organized)
python generate_midi.py --vibe serial --tempo 120 --output piece1.mid

# Aleatoric composition (probabilistic, organic)
python generate_midi.py --vibe aleatoric --tempo 100 --density 0.7

# Cluster composition (dense, textural)
python generate_midi.py --vibe cluster --tempo 80 --duration 64
```

### Parameters

- `--vibe` (serial|aleatoric|cluster): Composition technique
  - **serial**: 12-tone serialism with transformations (P/R/I/RI)
  - **aleatoric**: Controlled randomness with pitch bias
  - **cluster**: Dense pitch clouds around focal points

- `--scale` (chromatic|quarter|sixth): Pitch scale
  - **chromatic**: All 12 pitches (default)
  - **quarter**: Quarter-tones (24 pitches per octave)
  - **sixth**: Sixth-tones (36 pitches per octave)

- `--tempo` (40-300): Tempo in BPM (default: 120)

- `--duration`: Duration in quarter-note beats (default: 32)
  - 32 = ~8 seconds at 120 BPM

- `--density` (0.0-1.0): Note density
  - 0.0 = sparse, many rests
  - 0.6 = balanced (default)
  - 1.0 = dense, continuous notes

- `--randomness` (0.0-1.0): Randomness level (default: 0.3)
  - Lower = more predictable/organized
  - Higher = more chaotic

- `--pitch-bias` (0.0-1.0): Pitch preference for aleatoric (default: 0.5)
  - 0.0 = bias toward low pitches
  - 0.5 = balanced distribution
  - 1.0 = bias toward high pitches

- `--seed`: Random seed for reproducibility (default: 42)
  - Same seed = same composition every time
  - Different seed = different output

- `--output`: Output file path (default: output/composition.mid)

- `-v, --verbose`: Verbose output

### Examples

```bash
# Stockhausen-inspired serial piece
python generate_midi.py \
  --vibe serial \
  --scale chromatic \
  --tempo 120 \
  --duration 64 \
  --output stockhausen_piece.mid

# Organic, unpredictable aleatoric work
python generate_midi.py \
  --vibe aleatoric \
  --scale chromatic \
  --tempo 100 \
  --density 0.5 \
  --pitch-bias 0.7 \
  --seed 999

# Dense textural cluster
python generate_midi.py \
  --vibe cluster \
  --scale quarter \
  --tempo 80 \
  --duration 128 \
  --density 0.8

# Sparse, minimal piece
python generate_midi.py \
  --vibe aleatoric \
  --density 0.2 \
  --randomness 0.1

# Generate multiple variations (same settings, different seeds)
for seed in 1 2 3 4 5; do
  python generate_midi.py --vibe serial --seed $seed --output piece_$seed.mid
done
```

## Composition Techniques

### Serial/12-Tone (Serialism)
Follows Stockhausen's early serial method:
- Generates a random 12-tone row
- Applies transformations: P (Prime), R (Retrograde), I (Inversion), RI (Retrograde-Inversion)
- Distributes pitches across octaves for contour
- Most organized and predictable
- **Best for**: Systematic, organized, deterministic compositions

### Aleatoric (Controlled Randomness)
Probability-based pitch generation:
- Selects pitches based on statistical weights
- Constrained by density and pitch bias
- Velocity normally distributed (no extreme jumps)
- **Best for**: Organic, spontaneous-sounding but coherent pieces

### Cluster (Gruppen Technique)
Inspired by Stockhausen's Gruppen:
- Defines focal pitches (cluster centers)
- Generates dense note collections around each focal
- Very short granuled rhythms
- **Best for**: Textural, orchestral-like, complex soundscapes

## Output

All compositions are generated as standard MIDI (.mid) files:
- Compatible with FL Studio, Ableton Live, Logic Pro, GarageBand, etc.
- Use any virtual instrument or external synthesizer
- Can be further edited/arranged in your DAW

## Architecture

```
src/
├── core/
│   ├── note.py           # Note representation
│   ├── vibe.py           # Configuration parameters
│   ├── scale.py          # Scale systems (chromatic, microtonal)
│   └── generator.py      # Base generator class
├── generators/
│   ├── serial.py         # Serial/12-tone technique
│   ├── aleatoric.py      # Probabilistic technique
│   └── cluster.py        # Cluster/Gruppen technique
└── midi/
    └── writer.py         # MIDI file output
```

## Philosophy

This project aims to make algorithmic composition:
- **Accessible**: Simple CLI, sensible defaults, quick learning curve
- **Powerful**: Respect for musical structures; sophisticated techniques from Stockhausen and modernists
- **Musical**: Balances algorithmic integrity with intentional artistry; avoids mechanical repetition
- **Reproducible**: Seeding ensures consistency; easy to iterate on variations

The generator respects principles from:
- **Karlheinz Stockhausen**: Serialism, moment form, texture
- **Iannis Xenakis**: Stochastic processes, probability
- **Pierre Schaeffer**: Sound as material
- **John Cage**: Controlled indeterminacy

## Future Enhancements (Phase 2)

- Moment form generator (discrete compositional units)
- More scale types (pentatonic, major/minor modes, custom scales)
- Interactive mode (`--interactive` flag)
- Velocity curves (expression automation)
- Chord/harmonic structures
- Voice leading optimization
- Real-time MIDI generation
- Web interface

## Requirements

- Python 3.9+
- midiutil >= 1.2.3
- numpy >= 1.21.0

## Testing

```bash
# Run tests
pytest

# Generate and listen
python generate_midi.py --vibe serial --verbose --output test_serial.mid
python generate_midi.py --vibe aleatoric --verbose --output test_aleatoric.mid
python generate_midi.py --vibe cluster --verbose --output test_cluster.mid
```

## License

MIT License - Free for personal and commercial use

## Author

Created as an homage to early computer music pioneers, particularly Karlheinz Stockhausen's groundbreaking work in algorithmic composition.

---

**Enjoy composing!** 🎼
