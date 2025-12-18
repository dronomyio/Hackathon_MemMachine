# Quick Start Guide

Get the MemMachine Amnesia Test running in 3 simple steps!

## Prerequisites

- Docker and Docker Compose installed
- OpenAI API key (get one at https://platform.openai.com/api-keys)
- 5 minutes of your time

## Step 1: Configure Your API Key

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```bash
# Open with your favorite editor
nano .env
# or
vim .env
# or
code .env
```

Replace `sk-your-openai-api-key-here` with your actual API key:

```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
LLM_MODEL=gpt-4.1-mini
```

Save and close the file.

## Step 2: Run the Test

Start everything with one command:

```bash
docker compose up
```

**First run takes 2-3 minutes** as Docker downloads images and initializes databases.

You'll see:
1. PostgreSQL starting up
2. Neo4j starting up  
3. MemMachine connecting to databases
4. Benchmark test running

## Step 3: Watch the Results

The test will automatically:
-  Tell both agents a secret password
-  Ask 8 distraction questions
-  Test if they remember the password

Expected output:

```
======================================================================
                     MemMachine Amnesia Test
======================================================================

Phase 1: Telling the secret...
 BasicAgent received secret
 MemMachineAgent received secret

Phase 2: Asking distraction questions...
[... questions and answers ...]

Phase 3: Testing memory recall...

BasicAgent Response:
   FAILED - Could not recall the password

MemMachineAgent Response:
   SUCCESS - Correctly recalled the password

======================================================================
                       TEST SUCCESSFUL! 
      MemMachine agent retained memory while BasicAgent forgot!
======================================================================
```

## What Just Happened?

1. **BasicAgent** used a simple in-memory list (like most chatbots)
   - Limited to last 5 messages
   - Forgot the password after distraction questions

2. **MemMachineAgent** used persistent memory
   - Stored all messages in MemMachine
   - Retrieved the password using semantic search
   - Successfully recalled it!

## Run Again

To run the test again:

```bash
docker compose run benchmark
```

## Stop Everything

```bash
docker compose down
```

To also remove all data:

```bash
docker compose down -v
```

## Troubleshooting

### "Failed to connect to MemMachine"

Wait a bit longer. First startup takes time as databases initialize.

### "OPENAI_API_KEY environment variable is required"

Make sure you:
1. Created the `.env` file (not just `.env.example`)
2. Added your actual API key
3. Saved the file

### Both agents passed or both failed

This is unexpected! Check:
- Your API key is valid
- You have API credits available
- The model name is correct

## Using Google Gemini Instead

Edit your `.env` file:

```bash
LLM_PROVIDER=gemini
GOOGLE_API_KEY=your-google-api-key-here
LLM_MODEL=gemini-2.5-flash
```

Then run:

```bash
docker compose up --build
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the code in `benchmark/` directory
- Modify test questions in `benchmark/utils/test_runner.py`
- Try different LLM models

## Need Help?

- Check the [README.md](README.md) for full documentation
- Review logs: `docker compose logs`
- Visit [MemMachine GitHub](https://github.com/MemMachine/MemMachine)

---

