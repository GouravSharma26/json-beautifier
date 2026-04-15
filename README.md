# JSON Beautifier 🎨

A powerful CLI tool to format, validate, and colorize JSON with a clean dark terminal UI.

## Features

- ✨ **Syntax Highlighting** - Beautiful dark-themed JSON output
- ✅ **Validation** - Detect JSON syntax errors with line/column info
- 🎯 **Flexible Input** - Accept JSON from CLI args, files, or stdin
- 📝 **Format/Minify** - Pretty-print or compress JSON
- 💾 **File Output** - Save results to file
- 🎨 **Customizable** - Adjust indentation and disable colors if needed

## Installation

```bash
git clone https://github.com/yourusername/json-beautifier.git
cd json-beautifier
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux
pip install -r requirements.txt
```

## Usage

### **Format JSON** (with syntax highlighting)

From CLI argument:
```bash
python beautifier.py format '{"name":"John","age":30}'
```

From file:
```bash
python beautifier.py format -f data.json
```

From stdin:
```bash
cat data.json | python beautifier.py format
```

Custom indentation:
```bash
python beautifier.py format -f data.json --indent 4
```

Save to file:
```bash
python beautifier.py format -f messy.json -o pretty.json
```

Without colors:
```bash
python beautifier.py format -f data.json --no-color
```

### **Validate JSON**

Check if JSON is valid:
```bash
python beautifier.py validate '{"test":123}'
```

From file:
```bash
python beautifier.py validate -f data.json
```

### **Minify JSON**

Remove all whitespace:
```bash
python beautifier.py minify -f pretty.json -o minified.json
```

## Command Structure

```bash
python beautifier.py [COMMAND] [OPTIONS]
```

### Commands:
- `format` - Beautify and colorize JSON
- `validate` - Check JSON validity
- `minify` - Compress JSON

### Global Options:
- `-f, --file` - Read from file
- `-i, --indent` - Indentation spaces (default: 2)
- `-o, --output` - Save to file
- `--no-color` - Disable syntax highlighting

## Examples

```bash
# Pretty print with default 2-space indent
python beautifier.py format '{"users":[{"id":1,"name":"Alice"}]}'

# Validate file and check structure
python beautifier.py validate -f config.json

# Convert messy API response to readable format
curl https://api.example.com/data | python beautifier.py format

# Minify before sending (compress API payload)
python beautifier.py minify -f config.json -o config.min.json
```

## Architecture

- **Click** - Command-line interface framework
- **Pygments** - Syntax highlighting with custom dark theme
- **JSON** - Built-in Python JSON validation & formatting

## Why This Stack?

- **Click**: Clean, composable CLI groups (multiple commands)
- **Pygments**: Industry-standard syntax highlighting with custom themes
- **No external API calls**: 100% local, works offline

## License

MIT