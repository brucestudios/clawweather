# ClawWeather

A simple command-line tool to get current weather information for any location using the Open-Meteo API.

## Features

- Get current weather for any city by name
- Simple and intuitive interface
- No API key required (uses free Open-Meteo API)
- Lightweight and fast

## Installation

You can install ClawWeather via pip:

```bash
pip install clawweather
```

Or clone the repository and install locally:

```bash
git clone https://github.com/your-username/clawweather.git
cd clawweather
pip install -e .
```

## Usage

```bash
clawweather London
```

Output:

```
Weather in London:
  Temperature: 15°C
  Wind Speed: 10 km/h
  Humidity: 80%
```

## Configuration

No configuration needed. The tool uses the free Open-Meteo API which doesn't require an API key.

## API Used

- [Open-Meteo](https://open-meteo.com/) for weather data
- [Open-Meteo Geocoding API](https://geocoding-api.open-meteo.com/v1/search) for location lookup

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Contact

Your Name - [your-github-profile](https://github.com/your-username)

Project Link: [https://github.com/your-username/clawweather](https://github.com/your-username/clawweather)