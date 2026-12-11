# dns-suffix-policy-lab

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Test domain allow/deny policies with most-specific suffix matching at DNS label boundaries.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | ASCII DNS names, suffix rules and default action |
| Output | Offline allow/deny policy decisions |
| Limits | Not DNS enforcement or resolution; no wildcard, alias or encrypted-DNS handling. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py policy.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Dns #NetworkSecurity #Offline #Policy #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Evaluate normalized DNS names against ordered, most-specific suffix policies without intercepting traffic.

## Usage (Python 3.10+)

```sh
python tool.py policy.json
python -m unittest -v
```

Example JSON input:

```json
{
  "default": "allow",
  "rules": [
    {
      "suffix": "example.test",
      "action": "deny"
    },
    {
      "suffix": "safe.example.test",
      "action": "allow"
    }
  ],
  "queries": [
    "example.test",
    "safe.example.test",
    "notexample.test"
  ]
}
```

Accepts ASCII DNS host labels (including already encoded A-labels), not Unicode domain input. Case and a single trailing dot are normalized. Rules match the suffix itself or its subdomains at label boundaries. The most specific suffix wins, duplicate normalized suffixes are rejected. This is an offline policy model, not a DNS resolver or enforcement layer; aliases, encrypted DNS, DNS wildcards and IP literals are not modeled. Use synthetic names and never publish query logs.

## License
MIT. See LICENSE.
