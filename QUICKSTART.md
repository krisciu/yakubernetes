# Yakubernetes Quick Start

Get up and running with Yakubernetes in 5 minutes! 🚀

## Prerequisites

- `kubectl` installed and configured
- Python 3.7+
- A Kubernetes cluster (or minikube/kind for testing)

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd yakubernetes

# Install dependencies
pip3 install -r requirements.txt

# Make executable
chmod +x yakubectl

# Test it works
./yakubectl --help
```

## Your First Commands

### 1. List all experiments (pods)

```bash
./yakubectl observe experiments
```

Expected output:
```
DESIGNATION                  PERFECTION   STATE          RESURRECTIONS   DURATION
my-experiment-abc123         1/1          Experimenting  0               5m
```

### 2. Create an experiment from the examples

```bash
./yakubectl manifest -f examples/experiment.yaml
```

### 3. Watch your experiment

```bash
./yakubectl observe experiment yakub-experiment-001 --watch
```

### 4. See the experiment chronicles (logs)

```bash
./yakubectl chronicle experiment yakub-experiment-001
```

### 5. Inspect the experiment

```bash
./yakubectl examine experiment yakub-experiment-001
```

### 6. Access the specimen (container)

```bash
./yakubectl access experiment yakub-experiment-001 -- sh
```

### 7. Eliminate the experiment

```bash
./yakubectl eliminate experiment yakub-experiment-001
```

## Show the Banner!

```bash
./yakubectl --with-banner observe experiments
```

## Use as kubectl Replacement

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
alias kubectl='path/to/yakubectl'
```

Or install system-wide:

```bash
pip3 install -e .
```

## Common Commands Cheat Sheet

| What you want to do | Yakubernetes Command |
|---------------------|---------------------|
| List pods | `yakubectl observe experiments` |
| List deployments | `yakubectl observe projects` |
| List services | `yakubectl observe laboratories` |
| Create from file | `yakubectl manifest -f file.yaml` |
| Delete a pod | `yakubectl eliminate experiment <name>` |
| View logs | `yakubectl chronicle experiment <name>` |
| Exec into pod | `yakubectl access experiment <name> -- bash` |
| Scale deployment | `yakubectl propagate project <name> --replicas=3` |
| Get pod details | `yakubectl examine experiment <name>` |

## Disable Translation

If you need standard kubectl output (for scripts, etc.):

```bash
./yakubectl --yakub-off get pods
```

## Need Help?

- Full documentation: [README.md](README.md)
- Usage examples: [examples/USAGE_EXAMPLES.md](examples/USAGE_EXAMPLES.md)
- Terminology reference: See README.md

## Troubleshooting

### "kubectl not found"
Install kubectl first: https://kubernetes.io/docs/tasks/tools/

### "No resources found"
Normal message! It means your cluster/island has no experiments (pods) yet.

### Commands not working?
Make sure yakubectl is executable: `chmod +x yakubectl`

### Import errors?
Install dependencies: `pip3 install -r requirements.txt`

---

Now go forth and experiment! 🔬

