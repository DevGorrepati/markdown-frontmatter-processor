# Markdown Frontmatter Processor

A Python utility that automatically adds YAML frontmatter to markdown files with intelligent tag generation based on folder structure and content analysis.

## Features

✨ **Intelligent Tag Generation**
- Tags derived from folder names (primary)
- Tags extracted from markdown headings (H1, H2, H3)
- Tags suggested from list items and frequently mentioned keywords
- Customizable tag limits and skip patterns

📁 **Recursive Directory Processing**
- Processes all markdown files in a directory and all subdirectories
- Safe operation: skips files that already have frontmatter

🎯 **Lightweight Content Analysis**
- Uses efficient regex patterns (no heavy tokenization)
- Analyzes headings, lists, and keywords without significant overhead
- Maintains consistent tag naming (hyphenated, lowercase)

⚙️ **Highly Customizable**
- Easy-to-modify configuration options at the top of the script
- Control tag limits, date formats, skip patterns, and extraction rules
- Support for multiple extraction strategies

## Installation

### Requirements
- Python 3.6+
- No external dependencies (uses only standard library)

### Setup
```bash
git clone https://github.com/yourusername/markdown-frontmatter-processor.git
cd markdown-frontmatter-processor
```

## Quick Start

### 1. Configure the Script

Edit `frontmatter_processor.py` and update the customization section at the top:

```python
# 📁 ROOT DIRECTORY - Set this to your target directory path
TARGET_DIRECTORY = r"D:\Personal files\OneNote\OneNoteExport\Devi_Personal\Personal"

# 📅 CREATION DATE - Date to add to all frontmatter
CREATION_DATE = "2026-05-02"

# 🏷️  TAG GENERATION SETTINGS
FOLDER_TAG_LIMIT = 2              # Max tags from folder names
CONTENT_TAG_LIMIT = 3             # Max tags from file content
TOTAL_TAG_LIMIT = 5               # Max total tags per file

# 🚫 FOLDER NAMES TO SKIP
SKIP_FOLDER_PATTERNS = ['onenotexport', 'personal', 'files', 'documents', 'archive']
```

### 2. Run the Script

```bash
python frontmatter_processor.py
```

### 3. Review the Output

The script will display:
- Total markdown files found
- Each file processed with tags applied
- Completion summary

## Example

### Input
```markdown
# Monthly Budget
- Groceries
- Transportation
```

### Output
```markdown
---
title: Monthly Budget
created: 2026-05-02
source: OneNote
tags: [finance, monthly-budget, groceries]
---

# Monthly Budget
- Groceries
- Transportation
```

## How It Works

### Tag Generation Priority

The script generates tags in this order:

1. **Folder-based Tags** (Highest Priority)
   - Extracted from directory names
   - Most reliable and context-specific
   - Limited by `FOLDER_TAG_LIMIT`

2. **H1 Headings** (Secondary)
   - Main document topic
   - Only first H1 is used

3. **H2/H3 Headings** (Tertiary)
   - Section names and topics
   - Limited to first 2

4. **List Items** (Quaternary)
   - Key concepts from bullets
   - Limited to first 2

5. **Keywords** (Lowest Priority)
   - Frequently mentioned proper nouns
   - Must appear 2+ times

All tags are:
- Converted to lowercase
- Hyphenated (spaces become hyphens)
- Deduplicated
- Limited by `TOTAL_TAG_LIMIT`

### File Structure Recognition

Given a file path like:
```
D:\Personal files\OneNote\OneNoteExport\Devi_Personal\Personal\Finance\Budget_2026.md
```

The processor generates tags: `[finance, budget-2026]`

## Customization

### Tag Extraction Rules

Enable/disable specific extraction strategies:

```python
EXTRACT_H1_HEADINGS = True        # Extract from # headings
EXTRACT_H23_HEADINGS = True       # Extract from ## and ### headings
EXTRACT_LIST_ITEMS = True         # Extract from bullet/numbered lists
EXTRACT_KEYWORDS = True           # Extract frequently mentioned nouns
```

### Folder Skip Patterns

Ignore certain folder names when generating tags:

```python
SKIP_FOLDER_PATTERNS = ['onenotexport', 'personal', 'files', 'documents', 'archive']
```

### Tag Limits

Control how many tags are generated:

```python
FOLDER_TAG_LIMIT = 2              # Max from folder structure
CONTENT_TAG_LIMIT = 3             # Max from file content
TOTAL_TAG_LIMIT = 5               # Max per file
```

## Safety Features

✅ **Non-Destructive**
- Creates backup by keeping original content
- Only prepends frontmatter

✅ **Smart Skipping**
- Automatically skips files that already have frontmatter
- Prevents duplicate frontmatter addition

✅ **Clear Feedback**
- Displays each file processed
- Shows tags applied in real-time
- Provides completion summary

## Performance

- **Lightweight**: Uses only standard library regex patterns
- **Fast**: Processes typical markdown files in milliseconds
- **Scalable**: Efficiently handles directories with hundreds of files

## Troubleshooting

### "Directory not found"
- Ensure the `TARGET_DIRECTORY` path is correct
- On Windows, use raw strings: `r"C:\path\to\directory"`
- Check that the directory exists

### No files found
- Verify markdown files have `.md` extension (lowercase)
- Check file permissions
- Ensure files aren't in hidden directories

### Tags not as expected
- Review the tag generation priority (folder > H1 > H2/H3 > lists > keywords)
- Check if folder names match `SKIP_FOLDER_PATTERNS`
- Verify extraction rules are enabled

## Common Use Cases

### OneNote Export Processing
```python
TARGET_DIRECTORY = r"C:\Users\YourName\OneNoteExports"
CREATION_DATE = "2026-05-02"
SOURCE = "OneNote"
```

### Organizing Blog Posts
```python
FOLDER_TAG_LIMIT = 1
CONTENT_TAG_LIMIT = 5  # More content tags for blog posts
TOTAL_TAG_LIMIT = 6
```

### Adding Metadata to Notes
```python
EXTRACT_KEYWORDS = True  # Find repeated concepts
EXTRACT_LIST_ITEMS = True  # Use list items as tags
```

## Contributing

Feel free to fork, modify, and improve this script. Some ideas:

- Add support for different metadata formats (TOML, JSON)
- Implement custom tag filtering logic
- Add a dry-run mode
- Support for modifying existing frontmatter
- Integration with note-taking apps

## License

MIT License - Feel free to use this script for personal or commercial projects.

## Support

For issues, questions, or suggestions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review the code comments in `frontmatter_processor.py`
3. Open an issue on GitHub

---

**Made with ❤️ for markdown enthusiasts and OneNote users**
