# SatGate

SatGate. AI within limits.

An economic firewall for AI agents.

This plugin adds the satgate-trading skill and the SatGate connection to https://mcp.satgate.io/mcp. One Hermes command signs you in. SatGate sits between the agent and the broker. It enforces the owner's spending limits. Every order it allows or refuses gets a signed receipt.

## What you get

- The SatGate connection to https://mcp.satgate.io/mcp, set so Hermes asks you before each SatGate call. You sign in with one Hermes command, through Hermes's own OAuth. The plugin holds no token and no broker key.
- The satgate-trading skill: how caps, shared budgets, approvals and receipts work on Robinhood and Kalshi.

## What it does

An agent signed in this way can read and trade on the owner's Robinhood and Kalshi accounts, inside the limits the owner set. SatGate checks an order before it reaches the broker. A refused order is not sent. SatGate does not place an order on its own, and it does not hold the owner's trading money.

## What it does not do

It does not set limits. The owner sets them on the SatGate site. It sends no telemetry and reads no credential files. The bundled skill has no practice mode: orders are real.

## Before you install

- Network calls go to mcp.satgate.io.
- Sign-in is OAuth through Hermes, and Hermes stores it. The plugin holds no credentials.
- The agent can place real broker orders within the owner's limits.
- No telemetry.
- Hermes asks you before each SatGate call. You can allow a tool once, for the session, or always. Where nobody can answer (cron and other unattended runs), the call is refused.
- If nobody is there to approve the sign-in (cron, the messaging gateway, any other unattended run), the sign-in fails instead of waiting.

## Install and sign in

```
hermes plugins install satgate
hermes plugins enable satgate
hermes mcp add satgate --url https://mcp.satgate.io/mcp --auth oauth
```

The last command asks you to sign in to SatGate. Approve the connection there. The plugin does not contain a token. Signing in keeps the plugin's setting that Hermes asks before each call.

Then send your agent: "I approved it. Authorize the satgate MCP server with manage_connections, then run satgate_budget_check and tell me my limits."

## Set limits

The owner sets services and caps on the SatGate site, when approving the connection and any time after. The plugin cannot change them. The skill lists the ready-made choices.

## Limits of this plugin

SatGate limits only calls that go through it. An agent that also holds a broker key can go around it.

A shared budget does not replace the connection's own caps. An order has to pass both. This plugin cannot raise either.

The first sign-in needs a person. An unattended run does not wait for it.

The bundled skill is the trading guide. It is not a second set of limits.
