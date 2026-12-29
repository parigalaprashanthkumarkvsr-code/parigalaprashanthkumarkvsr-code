"""Run either agent from the command line or via the local web app."""
import argparse
import json
from engine import run, ollama_selector
from support import Support
from billing import Billing

AGENTS = {"support": Support, "billing": Billing}


def investigate(agent, query, use_model=False):
    if not isinstance(agent, str) or agent not in AGENTS:
        raise ValueError("Choose support or billing.")
    return run(AGENTS[agent](query), ollama_selector if use_model else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("agent", choices=AGENTS)
    parser.add_argument("query")
    parser.add_argument("--ollama", action="store_true")
    args = parser.parse_args()
    print(json.dumps(investigate(args.agent, args.query, args.ollama), indent=2))
