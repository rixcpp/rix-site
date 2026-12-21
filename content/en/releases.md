---
title: Releases
description: Published Rix Framework, PDF and CSV package versions verified through the Vix Registry.
route: /releases/
---
# Package releases

The Vix Registry currently resolves these package versions for a new native Vix project:

| Package | Registry version | Package page |
| --- | --- | --- |
| Rix Framework | 0.1.0 | [rixcpp/rix](https://registry.vixcpp.com/rixcpp/rix) · [history](/framework/releases/) |
| PDF | 0.1.0 | [rixcpp/pdf](https://registry.vixcpp.com/rixcpp/pdf) · [history](/libraries/pdf/releases/) |
| CSV | 0.1.0 | [rixcpp/csv](https://registry.vixcpp.com/rixcpp/csv) · [history](/libraries/csv/releases/) |

CSV's installed header reports `2.0.0` through `version()`, which disagrees with its Registry package version. Use the Vix lockfile and package digest when identifying the package acquired by a project. Each library maintains its own release history.
