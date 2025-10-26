# 🔬 Yakubernetes

> *"From the Island of Patmos, I engineered all"*

A humorous, Yakub-themed wrapper for `kubectl` that translates all Kubernetes terminology into the lore of Yakub from the Nation of Islam mythology. Manage your clusters with the power of selective breeding! 🧬

## What is this?

Yakubernetes (`yakubectl`) is a drop-in replacement for `kubectl` that reimagines Kubernetes through the lens of the Yakub narrative. All resource types, commands, and status messages are translated to match the lore of the mythical scientist who conducted breeding experiments on the island of Patmos.

**This is a satire/meme project.** It doesn't change any Kubernetes functionality - it's purely an aesthetic wrapper that translates terminology while preserving full `kubectl` compatibility.

## The Lore

According to Nation of Islam mythology, Yakub was a black scientist who lived 6,600 years ago and conducted selective breeding experiments on the island of Patmos to create different races. This project reimagines Kubernetes infrastructure as Yakub's laboratory.

## Features

- 🎨 **Full terminology translation**: All Kubernetes terms translated to Yakub-themed equivalents
- 🔄 **Drop-in replacement**: Works exactly like kubectl with all the same flags and arguments
- 🌈 **Colorized output**: Themed color scheme for different states (Perfected, Corrupted, etc.)
- ⚡ **Zero performance overhead**: Simple wrapper with direct kubectl execution
- 🎭 **Optional modes**: Can disable translation with `--yakub-off` flag
- 🖼️ **ASCII banner**: Show pride with `--with-banner` flag

## Installation

### Prerequisites

- Python 3.7 or higher
- `kubectl` already installed and configured
- A sense of humor

### Install from source

```bash
git clone https://github.com/yourusername/yakubernetes.git
cd yakubernetes
pip install -e .
```

### Make executable

```bash
chmod +x yakubectl
```

### Optional: Alias to kubectl

If you want to fully commit to the experience:

```bash
# Add to your ~/.bashrc or ~/.zshrc
alias kubectl='yakubectl'
```

## Terminology Guide

### Resources

| Kubernetes | Yakubernetes | Lore Reference |
|------------|--------------|----------------|
| `pod` | `experiment` | Yakub's breeding experiments |
| `deployment` | `project` | Scientific projects |
| `service` | `laboratory` | Service facilities |
| `namespace` | `island` | The island of Patmos |
| `node` | `subject` | Experimental subjects |
| `container` | `specimen` | Experimental specimens |
| `replicaset` | `generation` | Breeding generations |
| `configmap` | `formula` | Scientific formulas |
| `secret` | `sacred-knowledge` | Hidden knowledge |
| `job` | `task` | Experimental tasks |
| `cronjob` | `ritual` | Scheduled rituals |

### Commands

| Kubernetes | Yakubernetes |
|------------|--------------|
| `create` | `breed`, `manifest`, `engineer` |
| `delete` | `eliminate`, `purge` |
| `get` | `observe`, `witness` |
| `describe` | `inspect`, `examine` |
| `scale` | `propagate` |
| `rollout` | `evolve` |
| `apply` | `transmute` |
| `logs` | `chronicle`, `record` |
| `exec` | `access`, `enter` |

### Status Messages

| Kubernetes | Yakubernetes |
|------------|--------------|
| `Running` | `Experimenting` |
| `Pending` | `Manifesting` |
| `Succeeded` | `Perfected` |
| `Failed` | `Corrupted` |
| `CrashLoopBackOff` | `Unstable-Specimen` |
| `Ready` | `Perfected` |
| `True` | `Blessed` |
| `False` | `Cursed` |

## Usage Examples

### List all experiments (pods)

```bash
yakubectl observe experiments
# or
yakubectl witness experiments --all-islands
```

### Create a project (deployment)

```bash
yakubectl breed project my-project --image=nginx
# or
yakubectl manifest -f my-project.yaml
```

### Inspect an experiment (describe pod)

```bash
yakubectl examine experiment my-experiment-abc123
```

### Check experiment chronicles (logs)

```bash
yakubectl chronicle experiment my-experiment-abc123
```

### Scale a project (deployment)

```bash
yakubectl propagate project my-project --replicas=5
```

### Delete an experiment

```bash
yakubectl eliminate experiment my-experiment-abc123
# or
yakubectl purge experiment my-experiment-abc123
```

### Evolve a project (rollout)

```bash
yakubectl evolve status project my-project
yakubectl evolve restart project my-project
```

### Access a specimen (exec into container)

```bash
yakubectl access experiment my-experiment-abc123 -- /bin/bash
```

### Show the banner

```bash
yakubectl --with-banner observe experiments
```

### Disable translation (passthrough mode)

```bash
yakubectl --yakub-off get pods
# Acts exactly like: kubectl get pods
```

## How It Works

Yakubectl is a Python wrapper that:

1. **Intercepts your commands**: Translates Yakub terminology → Kubernetes terminology
2. **Calls kubectl**: Executes the actual kubectl command with translated args
3. **Captures output**: Gets stdout/stderr from kubectl
4. **Translates back**: Converts Kubernetes terms → Yakub terminology in output
5. **Displays**: Shows colorized, themed output

The translation happens purely at the display layer - all actual Kubernetes operations use standard terminology, so there's no risk to your cluster.

## Compatibility

- ✅ Works with all kubectl commands
- ✅ All flags preserved (`-n`, `--output`, `--kubeconfig`, etc.)
- ✅ Interactive commands supported (exec, logs -f, port-forward)
- ✅ Supports multiple kubeconfig contexts
- ✅ JSON/YAML output is NOT translated (keeps it machine-readable)

## Development

### Running tests

```bash
python -m pytest tests/
```

### Project structure

```
yakubernetes/
├── yakubectl              # Main CLI script
├── lib/
│   ├── translator.py      # Translation engine
│   ├── mappings.py        # Terminology dictionaries
│   ├── kubectl_wrapper.py # kubectl subprocess handler
│   └── formatter.py       # Output colorization
├── tests/
│   └── test_translation.py
├── README.md
├── requirements.txt
└── setup.py
```

## FAQ

**Q: Will this break my cluster?**  
A: No! It's just a display wrapper. All actual kubectl commands use standard Kubernetes terminology.

**Q: Can I use this in production?**  
A: Technically yes, but... why? (Please don't make your teammates learn Yakub lore to debug production issues.)

**Q: Does this work with kubectl plugins?**  
A: Yes! Any kubectl command or plugin works, though plugin-specific output won't be translated.

**Q: Is this offensive?**  
A: This is a satirical project that plays with mythology and tech culture. It's meant to be absurd and humorous, not to mock anyone's beliefs.

## Contributing

PRs welcome! Especially for:
- Additional terminology mappings
- Better ASCII art
- More elaborate lore integration
- Translation improvements

## License

MIT License - Do whatever you want with this, just don't blame me if your CTO sees it in production.

## Acknowledgments

- The Nation of Islam for the source mythology
- The Kubernetes project for making infrastructure management possible
- Everyone who appreciates absurdist humor in tech

---

*"No resources found in this island."* 🏝️

