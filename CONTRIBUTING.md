# Contributing to RiboDes_custom

Thank you for your interest in contributing to RiboDes_custom! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

We welcome contributions from the community! Here are several ways you can help:

### 🐛 Report Bugs

- Use the [GitHub Issues](https://github.com/yourusername/RiboDes_custom/issues) page
- Include detailed information about your system and the bug
- Provide steps to reproduce the issue
- Include error messages and logs

### 💡 Suggest Features

- Open a new issue with the "enhancement" label
- Describe the feature and its benefits
- Provide use cases and examples

### 🔧 Submit Code Changes

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Make your changes**
4. **Test your changes**
5. **Commit your changes**: `git commit -am 'Add feature'`
6. **Push to your branch**: `git push origin feature-name`
7. **Submit a pull request**

## 🛠️ Development Setup

### Prerequisites

- Python 3.7 or higher
- Git
- pip or conda

### Local Development

1. **Clone your fork:**
   ```bash
   git clone https://github.com/yourusername/RiboDes_custom.git
   cd RiboDes_custom
   ```

2. **Install development dependencies:**
   ```bash
   pip install -e ".[dev]"
   ```

3. **Set up pre-commit hooks (optional):**
   ```bash
   pre-commit install
   ```

### Code Style

We use several tools to maintain code quality:

- **Black**: Code formatting
- **Flake8**: Linting
- **MyPy**: Type checking
- **Pytest**: Testing

Run these tools before submitting:

```bash
# Format code
black .

# Check linting
flake8 .

# Type checking
mypy .

# Run tests
pytest
```

## 📝 Code Guidelines

### Python Style

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Write docstrings for all functions and classes
- Keep functions focused and single-purpose

### Documentation

- Update README.md if adding new features
- Add docstrings to new functions
- Include examples for new functionality
- Update requirements.txt for new dependencies

### Testing

- Write tests for new functionality
- Ensure existing tests pass
- Aim for good test coverage
- Use descriptive test names

## 🚀 Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new functionality
3. **Ensure all tests pass**
4. **Update version** if applicable
5. **Write a clear description** of changes
6. **Reference related issues**

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other

## Testing
- [ ] Tests pass locally
- [ ] New tests added
- [ ] Documentation updated

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/passed

## Related Issues
Closes #(issue number)
```

## 📋 Issue Templates

### Bug Report

```markdown
**Describe the bug**
Clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
Clear description of what you expected to happen.

**Environment:**
- OS: [e.g. macOS, Windows, Linux]
- Python version: [e.g. 3.8.5]
- RiboDes_custom version: [e.g. 1.2.0]

**Additional context**
Add any other context about the problem.
```

### Feature Request

```markdown
**Is your feature request related to a problem?**
Clear description of what the problem is.

**Describe the solution you'd like**
Clear description of what you want to happen.

**Describe alternatives you've considered**
Clear description of any alternative solutions.

**Additional context**
Add any other context or screenshots.
```

## 🏷️ Labels

We use labels to categorize issues and pull requests:

- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Improvements or additions to documentation
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention is needed
- `priority: high`: High priority issues
- `priority: low`: Low priority issues

## 📞 Getting Help

If you need help with contributing:

1. Check existing issues and discussions
2. Ask questions in issues
3. Contact maintainers directly

## 🙏 Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- GitHub contributors page

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to RiboDes_custom! 🎉 