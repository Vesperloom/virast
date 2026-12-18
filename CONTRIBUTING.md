# Contributing to VIRAST

Thanks for helping RTL creators. Every language pack, caption template and
bug report matters.

## Development setup

```bash
git clone https://github.com/Vesperloom/virast.git
cd virast
python -m pip install -e ".[transcribe,dev]"
python -m pytest
```

FFmpeg must be on your PATH for rendering tests.

## Guidelines

- Keep the core dependency-light: rendering must work with only Python + FFmpeg.
- RTL correctness is the product. Any caption change needs a rendered-frame
  check in at least one RTL language, not just unit tests.
- New languages: add hook words in `virast/highlights.py` and a sample in
  `examples/`.
- Small, focused PRs with a clear title. Link the issue you fix.

## Reporting bugs

Include your OS, Python and FFmpeg versions, the exact command, and — for
caption bugs — a screenshot of the rendered frame.
