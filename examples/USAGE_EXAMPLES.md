# Yakubernetes Usage Examples

This guide shows common kubectl commands translated to Yakubernetes terminology.

## Basic Operations

### List Resources

```bash
# List all experiments (pods)
yakubectl observe experiments

# List all projects (deployments)
yakubectl observe projects

# List all laboratories (services)
yakubectl observe laboratories

# List resources in a specific island (namespace)
yakubectl observe experiments -n my-island
yakubectl observe experiments --all-islands
```

### Create Resources

```bash
# Breed an experiment from a manifest
yakubectl breed -f experiment.yaml

# Manifest a project
yakubectl manifest -f project.yaml

# Engineer a laboratory (service)
yakubectl engineer laboratory my-lab --tcp=80:8080
```

### Inspect Resources

```bash
# Examine an experiment (describe pod)
yakubectl examine experiment my-experiment-abc123

# Inspect a project
yakubectl inspect project my-project

# Get detailed information in YAML
yakubectl observe experiment my-experiment -o yaml
```

### Modify Resources

```bash
# Propagate (scale) a project
yakubectl propagate project my-project --replicas=5

# Transmute (apply) changes
yakubectl transmute -f updated-manifest.yaml

# Alter (edit) a resource
yakubectl alter project my-project
```

### Delete Resources

```bash
# Eliminate an experiment
yakubectl eliminate experiment my-experiment-abc123

# Purge a project
yakubectl purge project my-project

# Eliminate all experiments in an island
yakubectl eliminate experiments --all -n my-island
```

## Advanced Operations

### Working with Chronicles (Logs)

```bash
# View experiment chronicles
yakubectl chronicle experiment my-experiment

# Follow chronicles in real-time
yakubectl chronicle -f experiment my-experiment

# View chronicles from a specific specimen
yakubectl chronicle experiment my-experiment -c specimen-name

# View the last 100 lines
yakubectl chronicle experiment my-experiment --tail=100
```

### Accessing Specimens (Exec)

```bash
# Access a specimen (exec into container)
yakubectl access experiment my-experiment -- /bin/bash

# Access a specific specimen in an experiment
yakubectl access experiment my-experiment -c specimen-name -- sh

# Run a command in a specimen
yakubectl access experiment my-experiment -- ls -la /sacred-knowledge
```

### Evolution (Rollouts)

```bash
# Check evolution status
yakubectl evolve status project my-project

# Evolve a project (restart)
yakubectl evolve restart project my-project

# View evolution history
yakubectl evolve history project my-project

# Undo evolution
yakubectl evolve undo project my-project
```

### Sacred Knowledge (Secrets) and Formulas (ConfigMaps)

```bash
# Observe sacred knowledge
yakubectl observe sacred-knowledges

# Manifest sacred knowledge
yakubectl manifest sacred-knowledge my-secret \
  --from-literal=password=yakub123

# Observe formulas
yakubectl observe formulas

# Manifest a formula
yakubectl manifest formula my-formula \
  --from-file=config.txt
```

### Working with Islands (Namespaces)

```bash
# List all islands
yakubectl observe islands

# Manifest a new island
yakubectl manifest island patmos-west

# Set default island context
yakubectl config set-context --current --island=patmos-west

# Eliminate an island
yakubectl eliminate island old-island
```

### Subjects (Nodes)

```bash
# List all subjects
yakubectl observe subjects

# Examine a subject
yakubectl examine subject worker-node-1

# Mark a subject as unschedulable
yakubectl cordon subject worker-node-1

# Drain a subject
yakubectl drain subject worker-node-1
```

## Useful Flags

### Output Formats

```bash
# YAML output
yakubectl observe experiments -o yaml

# JSON output
yakubectl observe experiments -o json

# Wide output (more columns)
yakubectl observe experiments -o wide

# Custom columns
yakubectl observe experiments -o custom-columns=DESIGNATION:.metadata.name,STATE:.status.phase
```

### Filtering and Sorting

```bash
# Filter by label
yakubectl observe experiments -l generation=first

# Sort by creation time
yakubectl observe experiments --sort-by=.metadata.creationTimestamp

# Show labels
yakubectl observe experiments --show-labels
```

### Special Yakubernetes Flags

```bash
# Show ASCII banner
yakubectl --with-banner observe experiments

# Disable translation (passthrough to kubectl)
yakubectl --yakub-off get pods
```

## Combining Operations

### Create and Monitor

```bash
# Manifest and watch
yakubectl manifest -f experiment.yaml && \
yakubectl observe experiment my-experiment --watch

# Breed and immediately access
yakubectl breed experiment test --image=busybox --restart=Never -- sleep 3600
yakubectl access experiment test -- sh
```

### Debugging Failed Experiments

```bash
# Check experiment status
yakubectl observe experiment failed-experiment

# Examine for details
yakubectl examine experiment failed-experiment

# View chronicles
yakubectl chronicle experiment failed-experiment

# View previous specimen chronicles (if restarted)
yakubectl chronicle experiment failed-experiment --previous
```

### Batch Operations

```bash
# Eliminate all corrupted experiments
yakubectl observe experiments --field-selector=status.phase=Failed -o name | \
  xargs yakubectl eliminate

# Propagate all projects in an island
for project in $(yakubectl observe projects -n my-island -o name); do
  yakubectl propagate $project --replicas=3
done
```

## Tips and Tricks

1. **Tab Completion**: The underlying kubectl tab completion still works!

2. **Use Aliases**: Create shorter aliases for common commands:
   ```bash
   alias yo='yakubectl observe'
   alias yb='yakubectl breed'
   alias ye='yakubectl eliminate'
   ```

3. **Mix and Match**: You can use either Yakub or standard kubectl terms:
   ```bash
   yakubectl observe pods        # Still works!
   yakubectl get experiments      # Also works!
   ```

4. **Disable When Needed**: Use `--yakub-off` for scripts or when you need standard output:
   ```bash
   yakubectl --yakub-off get pods -o json | jq '.items[].metadata.name'
   ```

5. **Keep kubectl**: Keep using regular kubectl alongside yakubectl - they work with the same cluster!

## Common Workflows

### Deploy a New Project

```bash
# 1. Manifest the project
yakubectl manifest -f project.yaml

# 2. Observe propagation
yakubectl observe project my-project --watch

# 3. Examine if needed
yakubectl examine project my-project

# 4. View chronicles
yakubectl chronicle project my-project
```

### Debug a Problematic Experiment

```bash
# 1. Check current state
yakubectl observe experiment problematic-exp

# 2. Get detailed info
yakubectl examine experiment problematic-exp

# 3. Check chronicles
yakubectl chronicle experiment problematic-exp

# 4. Access for investigation
yakubectl access experiment problematic-exp -- bash

# 5. If corrupted, eliminate and recreate
yakubectl eliminate experiment problematic-exp
yakubectl manifest -f experiment.yaml
```

### Update and Evolve

```bash
# 1. Modify manifest file
vim project.yaml

# 2. Transmute changes
yakubectl transmute -f project.yaml

# 3. Watch evolution
yakubectl evolve status project my-project

# 4. If something goes wrong, undo
yakubectl evolve undo project my-project
```

---

*"From these commands, all clusters are managed."* 🔬

