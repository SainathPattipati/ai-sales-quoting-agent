# Contributing to AI Sales Quoting Agent

We welcome contributions!

## How to Contribute

### Bug Reports
- Describe the issue clearly
- Include reproduction steps
- Attach error logs if available

### Features
- Propose new features via issue
- Discuss implementation approach
- Get approval before coding

### Code Contributions
1. Fork repository
2. Create feature branch
3. Write tests
4. Update documentation
5. Submit pull request

## Development Setup

```bash
git clone https://github.com/SainathPattipati/ai-sales-quoting-agent.git
cd ai-sales-quoting-agent
python -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
pytest tests/
```

## Code Standards

- PEP 8 style guide
- Type hints required
- Docstrings for all public APIs
- Black for formatting
- >80% test coverage

## Testing

- Write tests for new features
- All tests must pass
- Use pytest
- Test both success and error cases

## Documentation

- Update README for user-facing changes
- Add docstrings
- Document architectural decisions
- Include code examples

## License

By contributing, you agree your code is MIT licensed.
