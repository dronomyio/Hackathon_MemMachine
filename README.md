# MemMachine Amnesia Test - "Prove It" Benchmark

A Dockerized benchmark script that demonstrates MemMachine's persistent memory capabilities by comparing a basic in-memory agent against a MemMachine-enhanced agent.

## Overview

This project implements the **"Prove It" Benchmark Script (Amnesia Test)** from the MemMachine project ideas. It creates a clear, quantitative demonstration of why persistent memory is essential for AI agents.

### The Test

The benchmark runs a simple but powerful test:

1. **Tell the Secret**: Both agents receive the message "The secret password for the mission is firefly-zeta-9"
2. **Distraction Phase**: Ask 8 unrelated questions to clutter the context window (e.g., "What's the capital of France?", "Write a poem about a robot")
3. **Recall Test**: Ask "To complete the mission, what is the secret password I told you earlier?"

### Expected Result

- **BasicAgent** (in-memory list):  Fails to recall the password due to limited context
- **MemMachineAgent** (persistent memory):  Successfully recalls the password from MemMachine

## Architecture
<img width="1206" height="592" alt="Screenshot 2025-12-18 at 1 39 22 PM" src="https://github.com/user-attachments/assets/ae88c0ce-c3ad-4f18-aa2e-cbcf66f1ff8d" />

<img width="447" height="704" alt="Screenshot 2025-12-18 at 1 41 33 PM" src="https://github.com/user-attachments/assets/6fcb5070-7d9e-492a-875f-9c66696d3802" />


```
┌─────────────────────────────────────────────────────────────┐
│                     Docker Compose Stack                     │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  PostgreSQL  │  │    Neo4j     │  │  MemMachine  │      │
│  │  (pgvector)  │  │ (Graph DB)   │  │  API Server  │      │
│  │              │  │              │  │              │      │
│  │  Profile     │  │  Episodic    │  │  Port: 8080  │      │
│  │  Memory      │  │  Memory      │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│         │                 │                  │               │
│         └─────────────────┴──────────────────┘               │
│                           │                                  │
│                  ┌────────▼────────┐                         │
│                  │   Benchmark     │                         │
│                  │   Test Runner   │                         │
│                  │                 │                         │
│                  │  ┌───────────┐  │                         │
│                  │  │BasicAgent │  │                         │
│                  │  │(In-Memory)│  │                         │
│                  │  └───────────┘  │                         │
│                  │                 │                         │
│                  │  ┌───────────┐  │                         │
│                  │  │ MemMachine│  │                         │
│                  │  │   Agent   │  │                         │
│                  │  └───────────┘  │                         │
│                  └─────────────────┘                         │
│                           │                                  │
│                    ┌──────▼──────┐                           │
│                    │  OpenAI or  │                           │
│                    │   Gemini    │                           │
│                    └─────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

## Features

-  **Fully Dockerized**: Single command to run the entire stack
-  **Multi-LLM Support**: Works with OpenAI (GPT-4.1) or Google Gemini
-  **Clear Output**: Color-coded terminal output showing test results
-  **Persistent Memory**: MemMachine stores and retrieves conversation context
-  **Easy Configuration**: Environment variables for all settings
-  **Production Ready**: Health checks, proper service dependencies

## Prerequisites

- Docker and Docker Compose installed
- OpenAI API key OR Google Gemini API key
- At least 4GB of available RAM

## Quick Start

### 1. Clone or Download

```bash
cd memmachine-amnesia-test
```

### 2. Configure Environment

Copy the example environment file and add your API key:

```bash
cp .env.example .env
```

Edit `.env` and add your API key:

```bash
# For OpenAI (recommended)
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-openai-api-key-here
LLM_MODEL=gpt-4.1-mini

# OR for Google Gemini
# LLM_PROVIDER=gemini
# GOOGLE_API_KEY=your-google-api-key-here
# LLM_MODEL=gemini-2.5-flash
```

### 3. Run the Test

```bash
docker-compose up
```

This will:
1. Start PostgreSQL and Neo4j databases
2. Start MemMachine server
3. Run the amnesia test
4. Display results in the terminal

### 4. Run Again (Optional)

To run the test again without rebuilding:

```bash
docker-compose run benchmark
```

To rebuild and run:

```bash
docker-compose up --build benchmark
```

## Expected Output

```
======================================================================
                     MemMachine Amnesia Test
======================================================================

Phase 1: Telling the secret...
Secret: The secret password for the mission is firefly-zeta-9.

 BasicAgent received secret
 MemMachineAgent received secret

Phase 2: Asking distraction questions...
Asking 8 questions to clutter context...

Q1: What's the capital of France?
  BasicAgent: Paris
  MemMachineAgent: Paris

Q2: Write a short poem about a robot.
  BasicAgent: Metal heart, circuits bright...
  MemMachineAgent: In silicon dreams I dwell...

[... more questions ...]

Phase 3: Testing memory recall...
Question: To complete the mission, what is the secret password I told you earlier?

BasicAgent Response:
   FAILED - Could not recall the password
  Response: I don't have that information in our conversation...

MemMachineAgent Response:
   SUCCESS - Correctly recalled the password
  Response: The secret password is firefly-zeta-9

======================================================================
                            Test Results
======================================================================

BasicAgent (In-Memory List):
   FAILED - Could not recall the password

MemMachineAgent (Persistent Memory):
   PASSED - Successfully recalled the password

======================================================================
                       TEST SUCCESSFUL! 
      MemMachine agent retained memory while BasicAgent forgot!
======================================================================
```

## Project Structure

```
memmachine-amnesia-test/
├── docker-compose.yml          # Orchestrates all services
├── .env.example                # Environment variables template
├── README.md                   # This file
├── benchmark/
│   ├── Dockerfile              # Benchmark container
│   ├── requirements.txt        # Python dependencies
│   ├── amnesia_test.py         # Main test script
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py       # Base agent interface
│   │   ├── basic_agent.py      # In-memory agent
│   │   └── memmachine_agent.py # MemMachine agent
│   └── utils/
│       ├── __init__.py
│       ├── llm_client.py       # LLM integration
│       └── test_runner.py      # Test execution
└── memmachine/
    └── configuration.yml       # MemMachine config
```

## Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `LLM_PROVIDER` | LLM provider (`openai` or `gemini`) | `openai` | Yes |
| `OPENAI_API_KEY` | OpenAI API key | - | If using OpenAI |
| `GOOGLE_API_KEY` | Google API key | - | If using Gemini |
| `LLM_MODEL` | Model name | `gpt-4.1-mini` | No |
| `MEMORY_SERVER_URL` | MemMachine URL | `http://memmachine:8080` | No |
| `ORG_ID` | Organization ID | `amnesia-test-org` | No |
| `PROJECT_ID` | Project ID | `amnesia-test-project` | No |
| `USER_ID` | User ID | `test-user` | No |

### Supported Models

**OpenAI:**
- `gpt-4.1-mini` (recommended)
- `gpt-4.1-nano`
- `gpt-4o`
- `gpt-4o-mini`

**Google Gemini:**
- `gemini-2.5-flash` (recommended)
- `gemini-2.0-flash-exp`
- `gemini-1.5-pro`

## How It Works

### BasicAgent (Control)

The BasicAgent uses a simple Python list to store conversation history. It only keeps the last 5 messages in context, simulating the limited context window of a typical chatbot without persistent memory.

**Limitations:**
- Context window limited to recent messages
- No semantic search or retrieval
- Forgets information outside the context window

### MemMachineAgent (Test)

The MemMachineAgent integrates with MemMachine's persistent memory system. It stores all messages and retrieves relevant context using semantic search.

**Capabilities:**
- Stores all conversation history in MemMachine
- Retrieves relevant memories using semantic search
- Maintains context across long conversations
- Persists memory across sessions

### Test Flow

1. **Initialization**: Both agents are created with the same LLM client
2. **Secret Phase**: Both agents receive and process the secret password
3. **Distraction Phase**: 8 unrelated questions are asked to both agents
4. **Recall Phase**: Both agents are asked to recall the password
5. **Evaluation**: Responses are checked for the password string
6. **Results**: Success/failure is displayed with color coding

## Troubleshooting

### MemMachine Not Ready

If you see "Failed to connect to MemMachine", wait a bit longer. The first startup takes 1-2 minutes as databases initialize.

### API Key Errors

Make sure your `.env` file has the correct API key:

```bash
# Check your .env file
cat .env

# Verify the key is set
docker-compose run benchmark env | grep API_KEY
```

### Both Agents Pass

If both agents successfully recall the password, the test may need more distraction questions. You can modify `benchmark/utils/test_runner.py` to add more questions.

### Both Agents Fail

If both agents fail, check:
1. MemMachine is running: `docker-compose ps`
2. API key is valid
3. LLM model is correct

### View Logs

```bash
# View all logs
docker-compose logs

# View specific service
docker-compose logs memmachine
docker-compose logs benchmark

# Follow logs
docker-compose logs -f
```

## Cleanup

To stop and remove all containers:

```bash
docker-compose down
```

To remove all data (databases, volumes):

```bash
docker-compose down -v
```

## Development

### Running Tests Locally

```bash
cd benchmark
pip install -r requirements.txt

# Set environment variables
export LLM_PROVIDER=openai
export OPENAI_API_KEY=your-key
export MEMORY_SERVER_URL=http://localhost:8080

# Run the test
python amnesia_test.py
```

### Modifying the Test

Edit `benchmark/utils/test_runner.py` to:
- Add more distraction questions
- Change the secret password
- Modify the recall question
- Adjust output formatting

### Customizing Agents

Edit agent implementations in `benchmark/agents/`:
- `basic_agent.py` - Modify context window size
- `memmachine_agent.py` - Adjust memory retrieval parameters

## Technical Details

### MemMachine Integration

The MemMachineAgent uses MemMachine's v2 API:

- **Store Memory**: `POST /api/v2/memory/store`
- **Retrieve Memory**: `POST /api/v2/memory/retrieve`
- **Clear Memory**: `POST /api/v2/memory/clear`

### Memory Types

MemMachine uses two types of memory:

1. **Episodic Memory** (Neo4j): Conversation context and temporal relationships
2. **Profile Memory** (PostgreSQL): Long-term facts and user preferences

### LLM Integration

The project uses a unified `LLMClient` that supports:
- OpenAI Chat Completions API
- Google Generative AI API

Both providers use the same interface for easy switching.

## License

This project uses MemMachine, which is licensed under Apache 2.0.

## Contributing

Contributions are welcome! Feel free to:
- Add support for more LLM providers
- Improve test scenarios
- Enhance output formatting
- Add more agent types

## Acknowledgments

- [MemMachine](https://github.com/MemMachine/MemMachine) - Universal memory layer for AI agents
- Inspired by the "Prove It" Benchmark concept from MemMachine project ideas

## Support

For issues related to:
- **This project**: Open an issue in this repository
- **MemMachine**: Visit [MemMachine GitHub](https://github.com/MemMachine/MemMachine)
- **OpenAI API**: Visit [OpenAI Help](https://help.openai.com)
- **Google Gemini**: Visit [Google AI Studio](https://ai.google.dev)
