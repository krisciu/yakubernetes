# Contributing to Yakubernetes

First off, thanks for considering contributing to Yakubernetes! This is a satirical project meant for fun and learning.

## How Can I Contribute?

### Suggesting Enhancements

Have an idea for better Yakub-themed terminology? Open an issue with:
- The current Kubernetes term
- Your proposed Yakub-themed equivalent
- The lore justification

### Pull Requests

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-translation`)
3. Make your changes
4. Test your changes (`python3 -m pytest tests/`)
5. Commit your changes (`git commit -am 'Add amazing translation'`)
6. Push to the branch (`git push origin feature/amazing-translation`)
7. Open a Pull Request

### Adding New Translations

To add new terminology mappings:

1. Edit `lib/mappings.py`
2. Add to the appropriate dictionary:
   - `RESOURCE_MAPPINGS` for resource types
   - `ACTION_MAPPINGS` for verbs/commands
   - `STATUS_MAPPINGS` for status values
   - `OUTPUT_TERM_MAPPINGS` for output translations
   - `MESSAGE_MAPPINGS` for common messages

3. Add tests in `tests/test_translation.py`
4. Update the README.md terminology table

### Code Style

- Follow PEP 8
- Add docstrings to functions
- Keep the humor respectful
- Test your changes

### Testing

Run tests before submitting:

```bash
python3 -m pytest tests/ -v
```

Or run a quick smoke test:

```bash
./yakubectl --help | grep -i experiment
```

### Documentation

- Update README.md for user-facing changes
- Update USAGE_EXAMPLES.md for new usage patterns
- Add code comments for complex logic

## Development Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/yakubernetes.git
cd yakubernetes

# Install dependencies
pip3 install -r requirements.txt

# Make executable
chmod +x yakubectl

# Test it
./yakubectl observe experiments
```

## Project Structure

```
yakubernetes/
├── yakubectl              # Main CLI entry point
├── lib/
│   ├── translator.py      # Translation engine
│   ├── mappings.py        # Terminology dictionaries
│   ├── kubectl_wrapper.py # kubectl execution
│   └── formatter.py       # Output styling
├── tests/
│   └── test_translation.py
└── examples/              # Example manifests
```

## Guidelines

### Terminology Guidelines

When creating new translations:

1. **Keep it recognizable**: Users should be able to guess what it means
2. **Stay thematic**: Tie it to the Yakub lore (science, breeding, experiments)
3. **Be consistent**: Use similar patterns for similar resources
4. **Preserve plurals**: If Kubernetes uses plural, we should too

Examples:
- ✅ `pod` → `experiment` (recognizable, thematic)
- ✅ `deployment` → `project` (clear, scientific)
- ❌ `pod` → `thing` (too vague)
- ❌ `service` → `car` (no thematic connection)

### Code Guidelines

1. **Don't break kubectl compatibility**: All kubectl commands should work
2. **Handle edge cases**: Empty strings, special characters, etc.
3. **Preserve structure**: JSON/YAML output should remain parseable
4. **Test thoroughly**: Consider what happens with real kubectl output

### Testing Guidelines

Write tests for:
- New terminology mappings
- Edge cases (empty input, special characters)
- Complex kubectl output formats
- Flag handling

## Community

- Be respectful and kind
- Remember this is satire - keep it light
- Have fun with it!

## Questions?

Open an issue or start a discussion. We're here to help!

---

*"From careful contributions, perfect software is manifested."* 🔬

