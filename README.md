# dns-suffix-policy-lab

Created and owned by Shoukhin.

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
