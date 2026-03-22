# Quick Start Guide - Stockhausen MIDI Generator

## Installation & Setup

```bash
cd /Users/victor/Documents/GIT
pip install -r requirements.txt
```

## Basic Usage

```bash
# Generate default serial composition
python generate_midi.py

# Specify output location
python generate_midi.py --output my_piece.mid

# Use different technique
python generate_midi.py --vibe aleatoric
python generate_midi.py --vibe cluster
```

## Common Commands

### Serial (12-tone serialism)
```bash
# Stockhausen-style serial piece
python generate_midi.py --vibe serial --tempo 120 --duration 32

# With transformations
python generate_midi.py --vibe serial --duration 64 --seed 999
```

### Aleatoric (controlled randomness)
```bash
# Organic, unpredictable
python generate_midi.py --vibe aleatoric --density 0.5

# High pitch bias (favors high notes)
python generate_midi.py --vibe aleatoric --pitch-bias 0.8

# Low pitch bias (favors low notes)
python generate_midi.py --vibe aleatoric --pitch-bias 0.2
```

### Cluster (dense textures)
```bash
# Dense texture
python generate_midi.py --vibe cluster --density 0.8

# Sparse texture
python generate_midi.py --vibe cluster --density 0.2 --tempo 60
```

## Advanced Parameters

```bash
# Full control example
python generate_midi.py \
  --vibe serial \
  --scale chromatic \
  --tempo 100 \
  --duration 128 \
  --density 0.6 \
  --randomness 0.4 \
  --seed 42 \
  --output output/my_composition.mid \
  -v (verbose)
```

## Reproducibility

Same seed = same composition:
```bash
python generate_midi.py --vibe serial --seed 101 --output piece_v1.mid
python generate_midi.py --vibe serial --seed 101 --output piece_v2.mid
# Files are identical
```

## Generated Files

All MIDI files are in `output/` directory:
- Ready to import into FL Studio, Ableton, Logic Pro, etc.
- Standard .mid format (no special DAW requirements)
- Use any synthesizer/instrument you prefer

## Example Output Files

Generated examples:
- `output/example_serial.mid` - Classic serial composition
- `output/example_aleatoric.mid` - Probabilistic piece
- `output/example_cluster.mid` - Dense texture cluster
- `output/serial_quarter.mid` - Serial with quarter-tones
- `output/aleatoric_quarter.mid` - Aleatoric with microtones
- `output/cluster_sparse.mid` - Sparse cluster variation

## Tips for Good Results

1. **Serial**: Best at 120-140 BPM, 32-64 beats duration
2. **Aleatoric**: Sounds most musical at 0.4-0.7 density
3. **Cluster**: Increase duration (64+ beats) for more interesting texture
4. **Microtones**: Quarter-tone scale adds complexity, great for experimental work
5. **Seed variations**: Change seed to get different variations of same parameters

## For More Details

See README.md for full documentation of all parameters and techniques.
