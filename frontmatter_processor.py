"""
╔════════════════════════════════════════════════════════════════════════════════╗
║                                                                                ║
║  YAML Frontmatter Batch Processor (Smart Tags - Recursive)                    ║
║                                                                                ║
║  Purpose: Add YAML frontmatter to all markdown files in a directory tree      ║
║  with intelligent tags generated from folder names and content.               ║
║                                                                                ║
╚════════════════════════════════════════════════════════════════════════════════╝
"""

import os
from pathlib import Path
from datetime import datetime
import re
from collections import Counter

# ═══════════════════════════════════════════════════════════════════════════════
# ⚙️  CUSTOMIZATION OPTIONS - Edit these to change behavior
# ═══════════════════════════════════════════════════════════════════════════════

# 📁 ROOT DIRECTORY - Set this to your target directory path
# The script will recursively search all subdirectories for .md files
TARGET_DIRECTORY = r"D:\Personal files\OneNote\OneNoteExport\Devi_Personal\Personal"

# 📅 CREATION DATE - Date to add to all frontmatter
CREATION_DATE = "2026-05-02"

# 🏷️  TAG GENERATION SETTINGS
FOLDER_TAG_LIMIT = 2              # Max tags to extract from folder names
CONTENT_TAG_LIMIT = 3             # Max tags to extract from file content
TOTAL_TAG_LIMIT = 5               # Max total tags per file

# 🚫 FOLDER NAMES TO SKIP - These will be ignored when generating folder tags
SKIP_FOLDER_PATTERNS = ['onenotexport', 'personal', 'files', 'documents', 'archive']

# 🔤 CONTENT TAG EXTRACTION RULES
# These control how tags are suggested from headings, lists, and keywords
EXTRACT_H1_HEADINGS = True        # Extract from # headings
EXTRACT_H23_HEADINGS = True       # Extract from ## and ### headings
EXTRACT_LIST_ITEMS = True         # Extract from bullet/numbered lists
EXTRACT_KEYWORDS = True           # Extract frequently mentioned proper nouns

# ═══════════════════════════════════════════════════════════════════════════════


def extract_tags_from_content(content, max_tags=3):
    """
    Extract tags from markdown content using lightweight heuristics.
    
    This function analyzes the markdown file content to suggest relevant tags
    without expensive tokenization. It uses 4 strategies in priority order:
    
    1. H1 headings (#) - Usually the main topic
    2. H2/H3 headings (##, ###) - Section names/topics
    3. Bullet list items - Common list item content
    4. Keywords - Frequently mentioned proper nouns (capitalized words)
    
    Args:
        content: The markdown file content as a string
        max_tags: Maximum tags to extract from content (default: 3)
    
    Returns:
        List of tags extracted from content (strings with hyphens, no spaces)
    """
    tags = []
    
    # Strategy 1: Extract H1 headings (most important/highest priority)
    # These typically represent the main subject of the document
    if EXTRACT_H1_HEADINGS:
        h1_matches = re.findall(r'^# (.+)$', content, re.MULTILINE)
        if h1_matches:
            # Use first H1 as a tag, clean it up
            h1_text = h1_matches[0].strip()
            # Remove special characters and convert to lowercase
            tag = re.sub(r'[^a-z0-9\s-]', '', h1_text.lower()).strip()
            # Convert spaces to hyphens for proper tag format
            tag = '-'.join(tag.split())
            if tag and len(tag) > 2:  # Only add if meaningful length
                tags.append(tag)
    
    # Strategy 2: Extract H2/H3 headings (secondary priority)
    # These represent subsections and topics within the document
    if EXTRACT_H23_HEADINGS:
        h23_matches = re.findall(r'^(?:##|###) (.+)$', content, re.MULTILINE)
        for heading in h23_matches[:2]:  # Limit to first 2 H2/H3 headings
            text = heading.strip()
            # Clean up the text: remove special chars, lowercase, hyphenate
            tag = re.sub(r'[^a-z0-9\s-]', '', text.lower()).strip()
            tag = '-'.join(tag.split())
            # Only add if meaningful and not a duplicate
            if tag and len(tag) > 2 and tag not in tags:
                tags.append(tag)
    
    # Strategy 3: Extract bullet/numbered list items (tertiary priority)
    # List items often highlight key concepts
    if EXTRACT_LIST_ITEMS:
        list_items = re.findall(r'^[\s]*[-*+]\s+(.+)$', content, re.MULTILINE)
        for item in list_items[:2]:  # Limit to first 2 list items
            # Take first few words from each list item
            words = item.split()[:2]
            tag = '-'.join(words).lower()
            # Clean up the tag
            tag = re.sub(r'[^a-z0-9\s-]', '', tag).strip()
            # Only add if meaningful and not duplicate
            if tag and len(tag) > 2 and tag not in tags:
                tags.append(tag)
    
    # Strategy 4: Extract keywords (quaternary priority)
    # Look for proper nouns (capitalized words that appear 2+ times)
    # This catches repeated important concepts
    if EXTRACT_KEYWORDS:
        # Find all capitalized words/phrases in the document
        capitalized = re.findall(r'\b([A-Z][a-z]+(?:\s[A-Z][a-z]+)*)\b', content)
        # Count frequency of each capitalized phrase
        word_freq = Counter(capitalized)
        # Use the most frequent ones (if they appear 2+ times)
        for word, freq in word_freq.most_common(3):
            if freq >= 2 and len(word) > 3:  # Only if appears 2+ times and meaningful
                tag = word.lower().replace(' ', '-')
                # Only add if not already in tags and we haven't reached limit
                if tag not in tags and len(tags) < max_tags:
                    tags.append(tag)
    
    # Return only up to max_tags
    return tags[:max_tags]

def get_folder_tags(file_path):
    """
    Generate tags based on the folder structure.
    
    This function extracts meaningful tags from the directory path where the
    markdown file is located. For example:
    - D:\...\Personal\Finance\Budget.md → tag: "finance"
    - D:\...\Work\Projects\ProjectA.md → tags: "projects", "project-a"
    
    Args:
        file_path: Path object pointing to the markdown file
    
    Returns:
        List of tags derived from folder names (most specific first)
    """
    # Convert to Path object if needed and extract all parent directories
    path = Path(file_path)
    parent_dirs = path.parent.parts
    
    tags = []
    
    # Iterate through directories in reverse (from deepest to shallowest)
    # This helps us prioritize the most specific folders
    for directory in reversed(parent_dirs):
        # Clean up directory name for use as a tag:
        # - Convert to lowercase
        # - Replace underscores and spaces with hyphens
        tag = directory.lower().replace('_', '-').replace(' ', '-')
        # Remove any special characters (keep only alphanumeric and hyphens)
        tag = re.sub(r'[^a-z0-9-]', '', tag)
        
        # Only add the tag if:
        # 1. It's not empty after cleaning
        # 2. It's not in the skip list (generic names we want to ignore)
        # 3. We haven't already added it (avoid duplicates)
        if tag and tag not in SKIP_FOLDER_PATTERNS and tag not in tags:
            tags.append(tag)
            # Limit to FOLDER_TAG_LIMIT (customizable at top)
            if len(tags) >= FOLDER_TAG_LIMIT:
                break
    
    # Reverse the list to get most specific folder names first
    # (e.g., "Finance/Personal" becomes ["finance", "personal"] not ["personal", "finance"])
    return list(reversed(tags))

def add_frontmatter(file_path, created_date="2026-05-02"):
    """
    Add YAML frontmatter to a markdown file with intelligent tags.
    
    This function:
    1. Reads the markdown file
    2. Checks if it already has frontmatter (skips if it does)
    3. Generates tags from folder names and content
    4. Creates YAML frontmatter with metadata
    5. Writes the updated content back to the file
    
    Args:
        file_path: Path object pointing to the markdown file
        created_date: Date to use in frontmatter (YYYY-MM-DD format)
    
    Returns:
        Boolean - True if file was updated, False if skipped
    """
    # Read the file content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if file already has frontmatter (starts with ---)
    # If it does, skip this file to avoid duplicating frontmatter
    if content.startswith('---'):
        print(f"⏭️  Skipped (already has frontmatter): {file_path.name}")
        return False
    
    # Extract filename without extension for use as the title
    file_name = file_path.stem
    
    # Generate tags from multiple sources
    folder_tags = get_folder_tags(file_path)      # Tags from folder structure
    content_tags = extract_tags_from_content(content, max_tags=CONTENT_TAG_LIMIT)  # Tags from file content
    
    # Combine tags: folder tags first (more reliable), then content tags
    all_tags = folder_tags + content_tags
    
    # Remove duplicates while preserving order
    # This maintains the priority: folder tags first, then content tags
    unique_tags = []
    for tag in all_tags:
        if tag not in unique_tags:
            unique_tags.append(tag)
    
    # Limit to total tag limit (customizable at top)
    final_tags = unique_tags[:TOTAL_TAG_LIMIT]
    
    # Format tags for YAML - convert list to comma-separated string
    # If no tags found, use 'personal' as default
    tags_str = ', '.join(final_tags) if final_tags else 'personal'
    
    # Create the YAML frontmatter block
    # Format: --- (start block) ... metadata ... --- (end block) then blank line
    frontmatter = f"""---
title: {file_name}
created: {created_date}
source: OneNote
tags: [{tags_str}]
---

"""
    
    # Prepend frontmatter to the original file content
    new_content = frontmatter + content
    
    # Write the updated content back to the file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    # Display feedback to user with file path and tags applied
    tags_display = ', '.join(final_tags) if final_tags else '(default: personal)'
    # Show relative path for easier reading
    try:
        rel_path = file_path.relative_to(file_path.parent.parent.parent)  # Show nested structure
    except:
        rel_path = file_path.name
    print(f"✅ {str(rel_path):<58} | {tags_display}")
    
    return True

def process_directory(directory_path, verbose=False):
    """
    Process all markdown files in a directory and its subdirectories.
    
    This is the main function that orchestrates the entire operation:
    1. Validates the directory exists
    2. Finds all .md files recursively
    3. Calls add_frontmatter() for each file
    4. Displays progress and summary
    
    Args:
        directory_path: Path to the root directory to search
        verbose: Show detailed tag extraction info (currently unused)
    """
    # Convert to Path object for easier path manipulation
    path = Path(directory_path)
    
    # ─────────────────────────────────────────────────────────────
    # VALIDATION: Check if directory exists and is accessible
    # ─────────────────────────────────────────────────────────────
    if not path.exists():
        print(f"❌ Error: Directory not found: {directory_path}")
        return
    
    if not path.is_dir():
        print(f"❌ Error: Path is not a directory: {directory_path}")
        return
    
    # ─────────────────────────────────────────────────────────────
    # DISCOVERY: Find all markdown files recursively
    # ─────────────────────────────────────────────────────────────
    # rglob('*.md') searches recursively through all subdirectories
    # sorted() ensures consistent, alphabetical ordering
    md_files = sorted(path.rglob('*.md'))
    
    # Check if any markdown files were found
    if not md_files:
        print(f"⚠️  No markdown files found in: {directory_path}")
        return
    
    # ─────────────────────────────────────────────────────────────
    # DISPLAY HEADER: Show what we're about to do
    # ─────────────────────────────────────────────────────────────
    print(f"📁 Found {len(md_files)} markdown file(s)\n")
    print(f"{'File Path':<60} | Tags")
    print("-" * 100)
    
    # ─────────────────────────────────────────────────────────────
    # PROCESSING: Update each markdown file with frontmatter
    # ─────────────────────────────────────────────────────────────
    updated_count = 0
    for md_file in md_files:
        # Call add_frontmatter for each file
        # It returns True if the file was updated, False if skipped
        if add_frontmatter(md_file):
            updated_count += 1
    
    # ─────────────────────────────────────────────────────────────
    # SUMMARY: Display completion status
    # ─────────────────────────────────────────────────────────────
    print("-" * 100)
    print(f"\n✨ Complete! Updated {updated_count}/{len(md_files)} files")

if __name__ == "__main__":
    """
    Main entry point - This block runs when you execute the script directly.
    
    It displays a banner with customization info and calls process_directory()
    to start the batch processing operation.
    """
    
    # ═══════════════════════════════════════════════════════════════════════════
    # DISPLAY STARTUP BANNER
    # ═══════════════════════════════════════════════════════════════════════════
    print("=" * 100)
    print("YAML Frontmatter Batch Processor (Smart Tags - Recursive)")
    print("=" * 100)
    
    # Show current configuration
    print(f"\n📁 Target Directory: {TARGET_DIRECTORY}\n")
    print("Scanning subdirectories recursively for .md files...\n")
    
    # Show tag generation strategy
    print("Tag Generation Strategy:")
    print("  • Folder names (primary - highest priority)")
    print("  • H1/H2/H3 headings (secondary)")
    print("  • List items and keywords (tertiary)")
    print()
    
    # Show current settings
    print("Configuration:")
    print(f"  • Creation Date: {CREATION_DATE}")
    print(f"  • Folder Tags Limit: {FOLDER_TAG_LIMIT}")
    print(f"  • Content Tags Limit: {CONTENT_TAG_LIMIT}")
    print(f"  • Total Tags Per File: {TOTAL_TAG_LIMIT}")
    print(f"  • Skipped Folder Patterns: {', '.join(SKIP_FOLDER_PATTERNS)}")
    print()
    
    # ═══════════════════════════════════════════════════════════════════════════
    # START PROCESSING
    # ═══════════════════════════════════════════════════════════════════════════
    process_directory(TARGET_DIRECTORY)
