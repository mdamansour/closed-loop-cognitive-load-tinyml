# Documentation Directory

This folder contains all project documentation including:

- **SRS.tex**: Software & System Requirements Specification
- Technical architecture diagrams
- API documentation
- User manuals
- Design documents

## Building Documentation

### LaTeX Documents

To compile the SRS document:

```bash
pdflatex SRS.tex
pdflatex SRS.tex  # Run twice for table of contents
```

Or use your preferred LaTeX editor (TeXstudio, Overleaf, etc.)

### API Documentation (Python)

Generate Python API docs:

```bash
cd ..
sphinx-apidoc -o docs/api src/ml
cd docs
make html
```

## Document Standards

- Use Markdown for general documentation
- LaTeX for formal specifications and reports
- Include diagrams in `/docs/diagrams/` as SVG or PNG
- Keep documentation in sync with code changes
