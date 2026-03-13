from pathlib import Path
from typing import TYPE_CHECKING

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    PromptTemplate,
)
from langchain_core.runnables import Runnable
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

if TYPE_CHECKING:
    from typing import Any

    from langchain_core.language_models import LanguageModelInput
    from langchain_core.runnables import Runnable


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"

    prompt_path: Path = Path(__file__).parent
    dataset_path: Path = Path(__file__).parents[2] / "data" / "dataset.csv"


class PromptResult(BaseModel):
    """Expected format of prompt responses"""

    is_match: bool = Field(description="Whether or not the product and query match")
    corrected_query: str | None = Field(
        description="Corrected query if the product and query are not a match, None otherwise"
    )


def get_model(
    model: str, api_key: str
) -> Runnable[LanguageModelInput, dict[str, Any] | BaseModel]:
    """Initialize an OpenAI model instance with structured output defined"""

    return init_chat_model(model=model, api_key=api_key).with_structured_output(
        PromptResult
    )


def get_system_prompt(prompt_path: Path) -> SystemMessage:
    """
    Read the system prompt from a file and create a
    SystemMessage object from it
    """

    with open(prompt_path / "system_prompt.md") as fd:
        content = fd.read()

    return SystemMessage(content)


def get_user_prompt_template(
    prompt_path: Path,
) -> HumanMessagePromptTemplate:
    """
    Read the prompt template from file, renders it with the query
    and product description items, and creates a HumanMessage object
    from the result
    """

    with open(prompt_path / "prompt.md") as fd:
        template = fd.read()

    return HumanMessagePromptTemplate(prompt=PromptTemplate.from_template(template))


def create_chain(cfg: Config) -> Runnable[dict[str, str], PromptResult]:
    """
    Combine the prompts and model together into a chain
    """

    model = get_model(cfg.openai_model, cfg.openai_api_key)
    system_prompt = get_system_prompt(cfg.prompt_path)
    user_prompt_template = get_user_prompt_template(cfg.prompt_path)
    chat_prompt_template = ChatPromptTemplate.from_messages(
        [system_prompt, user_prompt_template]
    )

    chain: Runnable[dict[str, str], PromptResult] = chat_prompt_template | model

    return chain
