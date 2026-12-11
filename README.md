# Incident Recovery Timeline Audit

Created and owned by Shoukhin.

Evaluate incident detection and service restoration timelines against explicit recovery-time objectives.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "as_of": 1000,
  "default_rto_seconds": 300,
  "incidents": [
    {
      "id": "incident-a",
      "started_at": 200,
      "detected_at": 250,
      "restored_at": 400
    },
    {
      "id": "incident-b",
      "started_at": 800,
      "detected_at": 850
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | An as-of timestamp, a default recovery-time objective in seconds, and incident records with unique IDs, start, optional detection and restoration timestamps, and optional per-incident objectives. |
| Output | Elapsed detection/restoration or open incident durations, objective status, completed recovery counts and exact mean durations. |
| Limitations | Offline audit of supplied incident observations, not live outage detection or proof of restoration. A completed timestamp does not demonstrate service correctness. Missing detection times are excluded from detection means; open incidents are never counted as recovered. Times use one shared epoch. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#IncidentManagement #DisasterRecovery #Rto #Reliability #Sre #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
