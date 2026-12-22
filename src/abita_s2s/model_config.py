"""Own the GPT-Live model: voice, delegated reasoning, and the call behavior each session feeds."""

from datetime import datetime

from livekit.agents.inference.realtime import DuplexModel, DuplexSession

from abita_s2s.offices import EASTERN
from abita_s2s.prompt import thinker_instructions
from abita_s2s.runtime.silence import BackendResponses

SPEAKER_MODEL = "gpt-live-1.2"
SPEAKER_VOICE = "luciernaga"
THINKER_MODEL = "gpt-6.1-terra"
THINKER_REASONING_EFFORT = "high"


class CallModel(DuplexModel):
    """GPT-Live through LiveKit Inference that feeds each session to the call's backend tracker."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.backend = BackendResponses()

    def session(self) -> DuplexSession:
        live = super().session()
        self.backend.follow(live)
        return live


def create_model(office_knowledge: str, insurance_list: str) -> CallModel:
    now = datetime.now(EASTERN)
    return CallModel(
        model=f"openai/{SPEAKER_MODEL}",
        voice=SPEAKER_VOICE,
        extra_kwargs={
            "delegation_recovery": True,
            "responses_options": {
                "model": THINKER_MODEL,
                "reasoning": {"effort": THINKER_REASONING_EFFORT},
                "parallel_tool_calls": False,
                "instructions": thinker_instructions(
                    now, office_knowledge, insurance_list
                ),
            },
        },
    )
