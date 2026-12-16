# Setting up an n8n template

[Browse the templates](README.md) · [Import a workflow into n8n](https://docs.n8n.io/workflows/export-import/)

The templates import as inactive workflows. A manual run can still send messages, change records or call a paid service. Use test accounts and sample data for the first run.

## Configure the workflow

1. **Check the destinations.** Review request URLs, recipients, file paths, database tables and record IDs before connecting accounts. For a database update, select a disposable test record and confirm which row the node will change.
2. **Replace sample values.** Search the JSON for `REPLACE_ME_`, `@example.invalid` and `YOUR_`. These are literal markers. Also inspect prompts, code, request headers and example data for fixed values that a text search may miss.
3. **Connect your accounts.** Select the appropriate n8n credential in each node. Use a separate credential for each service, even when the labels match.
4. **Select your resources.** Choose the parent resource before the tab, table or folder. Check column names, data types and filters against your own data.
5. **Reconnect dependencies.** Import any required sub-workflows and select them in the calling nodes. For webhooks, set a unique path and use the [test URL](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/) while testing.

## Test one record

Start with a sample event or manual input. Inspect the output before each step that writes data, sends a message or publishes content. Check the result in the destination service. Once the test succeeds, enable the intended triggers and update webhook callers to use the production URL.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| A node is unavailable | Check your n8n version and whether the template depends on a community node. Review the package before installing it or choose a compatible replacement. |
| A request returns 401 or 403 | Confirm the host, credential type and permissions. If a request contains a dummy authorization header, remove it and configure the service’s authentication through n8n credentials. |
| A file or table is missing | Check that the selected account has access. Reselect the resource and refresh the field mappings. |
| A step asks for a private key or password | Keep secrets out of the workflow JSON. Use a credential where supported. If the step requires a secret in code or a request body, leave it disabled until you have a private way to supply that value. |

## Check the files locally

With Python 3 installed, run this command from the repository root.

```sh
python3 scripts/check_templates.py
```

The [validator](scripts/check_templates.py) checks JSON structure, node connections, credential references, selected authentication fields and embedded workflows. It runs offline. A passing check cannot confirm live service access or detect every secret in custom code.
