# Contributing to EcoStream NSDWQ

Thank you for your interest in contributing to EcoStream! This document provides guidelines for contributing to the project.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS
- Screenshots (if applicable)

### Suggesting Enhancements

Enhancement suggestions are welcome! Please:
- Check if the feature has already been requested
- Provide clear use case and benefits
- Include mockups or examples if possible

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/ecostream-nsdwq.git
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow PEP 8 style guidelines
   - Add docstrings to functions
   - Update documentation if needed

4. **Test your changes**
   ```bash
   pytest tests/
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "Add: Feature description"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## 📝 Code Style

- Follow **PEP 8** Python style guide
- Use meaningful variable names
- Add comments for complex logic
- Maximum line length: 100 characters

### Example:
```python
def calculate_compliance(df: pd.DataFrame, parameter: str) -> dict:
    """
    Calculate NSDWQ compliance for a water quality parameter.
    
    Args:
        df: DataFrame containing water quality data
        parameter: Name of parameter to analyze
        
    Returns:
        Dictionary with compliance metrics
    """
    # Implementation here
    pass
```

## 🧪 Testing

All new features should include tests:

```python
def test_compliance_calculation():
    """Test NSDWQ compliance calculation"""
    df = create_test_data()
    result = analyze_compliance(df, 'pH')
    assert result['compliance_rate'] >= 0
    assert result['compliance_rate'] <= 100
```

## 📚 Documentation

- Update README.md for user-facing changes
- Add docstrings for all functions
- Include examples in documentation

## 🎯 Priority Areas

We especially welcome contributions in:
- Additional water quality parameters
- Machine learning model improvements
- Geographic visualization enhancements
- Mobile responsiveness
- Multilingual support (Hausa, Yoruba, Igbo)

## 💡 Questions?

Feel free to:
- Open a discussion on GitHub
- Email: support@ecostream-nsdwq.com

## 📜 Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on what's best for the community
- Show empathy towards others

Thank you for contributing to water quality monitoring in Nigeria! 💧