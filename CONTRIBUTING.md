# 📋 Contributing to Virtual Try-On Application

We love your input! We want to make contributing to the Virtual Try-On Application as easy and transparent as possible, whether it's:

- 🐛 Reporting a bug
- 💡 Discussing the current state of the code
- 🚀 Submitting a fix
- 🌟 Proposing new features
- 👑 Becoming a maintainer

## 🔄 Development Process

We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

### 🌿 Git Flow

1. **Fork** the repository
2. **Create** a feature branch from `main`
3. **Make** your changes
4. **Test** your changes thoroughly
5. **Submit** a pull request

```bash
git checkout -b feature/amazing-feature
git commit -m 'Add some amazing feature'
git push origin feature/amazing-feature
```

## 🐛 Bug Reports

We use GitHub Issues to track public bugs. Report a bug by [opening a new issue](https://github.com/yourusername/VirtualTryOnApp/issues).

### 📝 Bug Report Template

**Great Bug Reports** tend to have:

- 🎯 **Quick summary** and/or background
- 🔢 **Steps to reproduce** - be specific!
- 💭 **What you expected** would happen
- 😞 **What actually happens**
- 💻 **Environment details** (OS, Python version, etc.)
- 📸 **Screenshots** if applicable

### 🔍 Bug Report Example

```markdown
**Bug**: Virtual try-on generates distorted results on high-resolution images

**Environment**:
- OS: Windows 11
- Python: 3.9.7
- App Version: 1.0.0
- GPU: NVIDIA GTX 1660

**Steps to Reproduce**:
1. Upload a 2048x2048 pixel image
2. Select "upper_body" region
3. Use prompt: "red t-shirt"
4. Generate with default settings

**Expected**: Normal try-on result
**Actual**: Distorted, stretched clothing appearance
**Screenshot**: [attach image]
```

## ✨ Feature Requests

Feature requests are welcome! Please provide:

- 🎯 **Clear description** of the feature
- 🎪 **Use cases** and examples
- 🔧 **Technical considerations** if any
- 📊 **Priority level** (nice-to-have vs critical)

## 🔧 Development Setup

### 📋 Prerequisites

- Python 3.8+ (3.9+ recommended)
- Git
- Virtual environment tool (venv, conda, etc.)
- 8GB+ RAM for AI model testing

### 🚀 Setup Steps

```bash
# 1. Fork and clone
git clone https://github.com/yourusername/VirtualTryOnApp.git
cd VirtualTryOnApp

# 2. Create virtual environment
python -m venv dev-env
source dev-env/bin/activate  # Linux/Mac
# dev-env\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment
cp .env.example .env
# Edit .env with your configuration

# 5. Test installation
python install.py
streamlit run streamlit_app_enhanced.py
```

## 🧪 Testing

### 🔬 Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test categories
python -m pytest tests/unit/
python -m pytest tests/integration/

# Run with coverage
python -m pytest --cov=app tests/
```

### ✅ Testing Guidelines

- **Unit Tests**: Test individual functions and classes
- **Integration Tests**: Test component interactions
- **UI Tests**: Test Streamlit and FastAPI interfaces
- **Model Tests**: Test AI model integration (may require GPU)

### 🎯 Test Coverage

Aim for:
- **Core Logic**: 90%+ coverage
- **API Endpoints**: 85%+ coverage
- **UI Components**: 70%+ coverage
- **Utilities**: 95%+ coverage

## 📝 Code Style

### 🐍 Python Style Guide

We follow **PEP 8** with some modifications:

```python
# Use black for formatting
black --line-length 88 .

# Use isort for imports
isort .

# Use flake8 for linting
flake8 app/ tests/
```

### 📁 File Organization

```
app/
├── services/           # Business logic
│   └── tryon/         # AI model services
├── utils/             # Utility functions
├── models/            # Data models
└── tests/             # Test files
```

### 🏷️ Naming Conventions

- **Files**: `snake_case.py`
- **Classes**: `PascalCase`
- **Functions/Variables**: `snake_case`
- **Constants**: `UPPER_SNAKE_CASE`
- **Private**: `_leading_underscore`

## 🎨 Frontend Guidelines

### 🌐 Streamlit Components

- **Consistent Layout**: Use columns and containers
- **Error Handling**: Graceful degradation
- **Performance**: Cache expensive operations
- **Accessibility**: Alt text for images, clear labels

### ⚡ FastAPI Standards

- **RESTful Design**: Follow REST principles
- **Documentation**: Comprehensive OpenAPI docs
- **Validation**: Use Pydantic models
- **Error Responses**: Consistent error format

## 📦 Pull Request Process

### ✅ PR Checklist

Before submitting:

- [ ] 🧪 **Tests Pass**: All existing tests pass
- [ ] 📝 **New Tests**: Added tests for new functionality
- [ ] 📖 **Documentation**: Updated relevant docs
- [ ] 🎨 **Code Style**: Follows project conventions
- [ ] 🔄 **No Conflicts**: Rebased on latest main
- [ ] 📋 **Description**: Clear PR description

### 📋 PR Template

```markdown
## 🎯 Description
Brief description of changes

## 🔧 Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## 🧪 Testing
- [ ] Added/updated tests
- [ ] Manual testing completed
- [ ] Performance impact considered

## 📸 Screenshots (if applicable)
Add screenshots for UI changes

## 📝 Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests pass locally
```

## 🏗️ Architecture Guidelines

### 🔧 Core Principles

- **Separation of Concerns**: Clear module boundaries
- **Dependency Injection**: Avoid tight coupling
- **Error Handling**: Graceful error management
- **Performance**: Optimize for user experience
- **Security**: Validate all inputs

### 📊 Data Flow

```
User Input → Validation → Processing → AI Model → Result → Display
```

### 🎯 Design Patterns

- **Service Layer**: Business logic isolation
- **Factory Pattern**: Model creation
- **Observer Pattern**: Progress updates
- **Strategy Pattern**: Different processing methods

## 🤝 Community

### 💬 Communication

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General questions and ideas
- **Pull Requests**: Code contributions and reviews

### 🎯 Contribution Areas

#### 🚀 High Priority
- Performance optimizations
- Bug fixes
- Documentation improvements
- Test coverage

#### 🌟 Medium Priority
- New AI model integrations
- UI/UX enhancements
- API improvements
- Mobile responsiveness

#### 💡 Ideas Welcome
- Creative features
- Integration ideas
- Deployment strategies
- Community tools

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be:
- Listed in `CONTRIBUTORS.md`
- Mentioned in release notes
- Given appropriate credit in documentation

---

## 🎉 Thank You!

Every contribution makes this project better for everyone. Whether you're fixing a typo or adding a major feature, we appreciate your effort!

**Happy Coding! 🚀**
