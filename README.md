# Distance Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Distance Calculator — great-circle (haversine) distance between world cities or raw coordinates, in km/miles with flight-time estimate.

## Features

- Great-circle (haversine) distance between 24 world cities
- Distance between raw latitude/longitude coordinates
- Results in kilometres and miles, with an estimated flight time
- `--list` shows every supported city

## How to Run

```bash
python3 distance_calculator.py
```

```bash
python3 distance_calculator.py --from Delhi --to London
python3 distance_calculator.py --list
```

## Example Output

```
Distance Calculator - demo
Delhi -> London: 6,711 km (4,170 miles)  |  ~7.5 h by air at 900 km/h
Delhi -> Mumbai: 1,148 km (713 miles)  |  ~1.3 h by air at 900 km/h
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: https://shabdvyas.in
- GitHub: https://github.com/shabdvyas
