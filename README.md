# Label Correction Exercise

This repo contains my solution for the ESCI dataset label correction exercise.

The final output results are in `output.csv`.

All setup instruction are for Linux.

## Local Setup

### Dependencies

To install the project dependencies, run `uv sync`.

If `uv` is not installed, you installed the dependencies with the following commands:
- `python -m venv .venv`
- `source .venv/bin/activate`
- `pip install .`

### Dataset

The compressed version of the dataset is in the `/data` directory. This needs to be decompressed with `gunzip ./data/dataset.csv.gz`.

The full ESCI dataset is only required if building this dataset from scratch. There is a Python script `/scripts/build_dataset.py` that was used to build the subset of the ESCI dataset used in this exercise.

### Environment

To be able to access the OpenAI models used, you need to add a valid OpenAI API Key to a .env file (or environment variable). The variable should be called OPENAI_API_KEY.

An example `.env` file may look like:

```
OPENAI_API_KEY="my-super-secret-key"
```

## Running The Code

A task runner called "invoke" should be installed as a dev dependency. This provides a simpler way to run the programs. To run "invoke", ensure that you have the virtual environment active. The command to use "invoke" is `inv`. A few commands are setup for invoke (they can be found in `/tasks.py`, invoke is just a convience wrapper around the commands found in `tasks.py`). These are:
- `inv build-dataset`: Builds the dataset used for this exercise from the larger ESCI dataset using the `build_dataset.py` script. This assumes that the "esci-data" repo has the same parent directory as this repo. If that is not the case, the path to "esci-data" can be modified in `tasks.py` or by passing the `--esci-repo` flag when running the `build_dataset.py` script directly.
- `inv run`: Runs the main label correction program. Is run as a module (with `python -m`).
- `inv format`: Runs some quick formatting of the code
- `inv lint`: Runs some linting and type checking

## Key Desicions

### LLM Choice

I initially tried to use a small local LLM via Ollama, Smollm2-135M. I am developing in a virtual machine that does not have GPU access, so I am limited to fairly small models. This model did not do very well, so I decided to switch to OpenAI gpt-4o-mini instead. I figured this would allow me to focus on improving the prompt and not worrying about if I had picked too small a model for the job, as gpt-4o-mini should be more than capable of the task.

A key consideration when picking models was the support for structured output (both have it). This allowed me to instruct the models to always return a consistent output format.

### Tool Choice

I decided to go with langchain as the main framework. It provides a unified way to interact with models and prompts regardless of the provider (it made switching from Ollama to OpenAI models very quick). It also made the prompt formatting much simpler than it would've been otherwise. In my case, I have a static system prompt, and a dynamic prompt template that is hydrated per example. It was fairly straightforward to use the tools provided by langchain to setup a chain that correctly used the system prompt, hydrated the user prompt template, and passed it to the model.

I primarly picked langchain over similar tools like Pydantic AI due to my familiarity with langchain.

### Result Checking

Looking at a CSV of text to try to determine if the model made a valid choice for whether or not the product and query matched up was not really easy to do, so I put together a very basic notebook to show the examples for each query to examine how well it did. That too was hard to read as most of the text was getting cutoff. So to make it easier and quicker to look at each example and see if the model correctly classified the pair as a match or not (and possible generated a corrected query), I set up a fairly simple Gradio app.

I choice gradio over streamlit mainly because I wanted to run this simple visualization within the notebook. I am much more comfortable with streamlit, and much prefer it, but last I checked streamlit apps cannot be embedded into a notebook.
