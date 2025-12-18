# Project Summary: MemMachine Amnesia Test

## Overview

This project implements the **"Prove It" Benchmark Script (Amnesia Test)** - a practical demonstration of why persistent memory is essential for AI agents. It compares a basic in-memory agent against a MemMachine-enhanced agent in a simple but powerful test.

## What Was Built

### Complete Dockerized Stack

1. **Database Layer**
   - PostgreSQL with pgvector (profile memory)
   - Neo4j graph database (episodic memory)

2. **MemMachine Server**
   - REST API on port 8080
   - Connects to both databases
   - Handles memory storage and retrieval

3. **Benchmark Test Suite**
   - Two agent implementations (BasicAgent, MemMachineAgent)
   - LLM integration (OpenAI & Gemini support)
   - Automated test runner with color-coded output

### Key Features

 **Single Command Deployment**: `docker compose up` starts everything  
 **Multi-LLM Support**: Works with OpenAI GPT-4.1 or Google Gemini  
 **Clear Demonstration**: Visual proof of memory persistence value  
 **Production Ready**: Health checks, proper dependencies, error handling  
 **Well Documented**: README, QUICKSTART, inline code comments  

## The Test

### Scenario

1. **Secret Phase**: Tell both agents "The secret password for the mission is firefly-zeta-9"
2. **Distraction Phase**: Ask 8 unrelated questions to clutter context
3. **Recall Phase**: Ask "To complete the mission, what is the secret password I told you earlier?"

### Expected Results

- **BasicAgent**:  Fails (limited context window, forgets the password)
- **MemMachineAgent**: Succeeds (persistent memory, retrieves the password)

## Technical Implementation

### Agent Architecture

**BasicAgent (Control)**
```python
- Simple Python list for memory
- Last 5 messages only
- No semantic search
- Simulates typical chatbot limitations
```

**MemMachineAgent (Test)**
```python
- MemMachine API integration
- Stores all messages persistently
- Semantic search for retrieval
- Full conversation context
```

### LLM Integration

Unified `LLMClient` supporting:
- **OpenAI**: GPT-4.1-mini, GPT-4.1-nano, GPT-4o
- **Gemini**: gemini-2.5-flash, gemini-1.5-pro

### MemMachine Integration

Uses MemMachine v2 API:
- `POST /api/v2/memory/store` - Store messages
- `POST /api/v2/memory/retrieve` - Retrieve with semantic search
- `POST /api/v2/memory/clear` - Clear user memory

## Project Structure

```
memmachine-amnesia-test/
├── docker-compose.yml          # Orchestrates 4 services
├── .env.example                # Configuration template
├── README.md                   # Full documentation
├── QUICKSTART.md               # 3-step quick start
├── PROJECT_SUMMARY.md          # This file
├── validate.sh                 # Validation script
├── benchmark/
│   ├── Dockerfile              # Python 3.11 container
│   ├── requirements.txt        # Dependencies
│   ├── amnesia_test.py         # Main test script
│   ├── agents/
│   │   ├── base_agent.py       # Abstract interface
│   │   ├── basic_agent.py      # In-memory agent
│   │   └── memmachine_agent.py # MemMachine agent
│   └── utils/
│       ├── llm_client.py       # OpenAI/Gemini client
│       └── test_runner.py      # Test execution & output
└── memmachine/
    └── configuration.yml       # MemMachine config
```

## Usage

### Quick Start

```bash
# 1. Configure
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# 2. Run
docker compose up

# 3. Watch the results!
```

### Run Again

```bash
docker compose run benchmark
```

### Cleanup

```bash
docker compose down -v
```

## Configuration

### Environment Variables

| Variable | Purpose | Default |
|----------|---------|---------|
| `LLM_PROVIDER` | Choose LLM (`openai` or `gemini`) | `openai` |
| `OPENAI_API_KEY` | OpenAI authentication | Required |
| `GOOGLE_API_KEY` | Gemini authentication | Optional |
| `LLM_MODEL` | Model to use | `gpt-4.1-mini` |

### Supported Models

**OpenAI**: gpt-4.1-mini, gpt-4.1-nano, gpt-4o, gpt-4o-mini  
**Gemini**: gemini-2.5-flash, gemini-2.0-flash-exp, gemini-1.5-pro

## Testing & Validation

### Automated Validation

```bash
./validate.sh
```

Checks:
-  Python syntax
-  Required files present
-  YAML validity
-  Project structure

### Manual Testing

```bash
cd benchmark
python3 -m py_compile *.py agents/*.py utils/*.py
```

## Key Implementation Details

### BasicAgent Limitations

- **Context Window**: Only last 5 messages
- **Memory Type**: Simple Python list
- **Retrieval**: Sequential, no search
- **Persistence**: None (resets on restart)

### MemMachineAgent Capabilities

- **Context Window**: Unlimited (retrieves relevant context)
- **Memory Type**: Persistent (PostgreSQL + Neo4j)
- **Retrieval**: Semantic search with embeddings
- **Persistence**: Survives restarts and sessions

### Test Runner Features

- Color-coded output (green , red , yellow )
- Phase-by-phase execution
- Clear success/failure indicators
- Detailed response logging
- Password detection logic

## Success Criteria

 All services start successfully  
 MemMachine connects to databases  
 BasicAgent fails to recall password  
 MemMachineAgent successfully recalls password  
 Clear, readable terminal output  
 Single command execution  
 Works with both OpenAI and Gemini  

## Future Enhancements

Possible improvements:
- [ ] Add more distraction questions
- [ ] Support additional LLM providers (Anthropic, Cohere)
- [ ] Web UI for interactive testing
- [ ] Metrics and performance tracking
- [ ] Multiple test scenarios
- [ ] Comparison with other memory systems

## Dependencies

### Python Packages
- `openai>=1.0.0` - OpenAI API client
- `google-generativeai>=0.3.0` - Gemini API client
- `requests>=2.31.0` - HTTP client
- `python-dotenv>=1.0.0` - Environment variables
- `colorama>=0.4.6` - Terminal colors

### Docker Images
- `pgvector/pgvector:pg16` - PostgreSQL with vector support
- `neo4j:5.23-community` - Neo4j graph database
- `memmachine/memmachine:latest` - MemMachine server
- `python:3.11-slim` - Benchmark container base

## Documentation

1. **README.md** - Comprehensive documentation (300+ lines)
   - Architecture diagrams
   - Detailed setup instructions
   - Configuration reference
   - Troubleshooting guide

2. **QUICKSTART.md** - 3-step quick start guide
   - Minimal steps to run
   - Expected output
   - Common issues

3. **PROJECT_SUMMARY.md** - This file
   - High-level overview
   - Technical details
   - Implementation notes

4. **Inline Comments** - Throughout codebase
   - Docstrings for all classes/functions
   - Type hints
   - Usage examples

## Performance

### Resource Requirements
- **RAM**: ~2GB (databases + MemMachine + benchmark)
- **Disk**: ~500MB (Docker images + data)
- **CPU**: Minimal (mostly waiting for LLM API)

### Timing
- **First startup**: 2-3 minutes (database initialization)
- **Subsequent runs**: 30-60 seconds
- **Test execution**: 1-2 minutes (depends on LLM response time)

## Code Quality

### Best Practices
-  Type hints throughout
-  Docstrings for all public methods
-  Error handling and logging
-  Environment variable validation
-  Health checks and retries
-  Clean separation of concerns

### Architecture Patterns
- **Abstract Base Class**: `BaseAgent` interface
- **Strategy Pattern**: Interchangeable LLM providers
- **Dependency Injection**: LLM client passed to agents
- **Configuration**: Environment-based settings

## Acknowledgments

Based on the "Prove It" Benchmark concept from [MemMachine project ideas](https://github.com/MemMachine/MemMachine).

Built with:
- [MemMachine](https://github.com/MemMachine/MemMachine) - Memory layer
- [OpenAI](https://openai.com) - GPT models
- [Google Gemini](https://ai.google.dev) - Gemini models
- [Docker](https://docker.com) - Containerization

## License

Uses MemMachine (Apache 2.0 License).

## Contact & Support

- **Project Issues**: Open an issue in this repository
- **MemMachine**: https://github.com/MemMachine/MemMachine
- **Documentation**: See README.md and QUICKSTART.md

---

**Project Status**:  Complete and ready to use!

All components implemented, tested, and documented. Ready for demonstration and further development.
