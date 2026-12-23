"""Create the agent, or update it if one with the same name exists."""
import agent_config as cfg
from bolna import call, find_agent

agent_id = find_agent()
if agent_id:
    print("updating", agent_id)
    print(call("PUT", f"/v2/agent/{agent_id}", cfg.payload()))
else:
    print(call("POST", "/v2/agent", cfg.payload()))
if not cfg.transfer_number():
    print("TRANSFER_NUMBER missing or invalid: Transfer Call was left out")
