#!/usr/bin/env python3
"""
W3C Accessibility Corpus Extractor

Extracts content from W3C accessibility repos into:
1. Training corpus (JSONL) - clean text with metadata
2. Reference corpus (Markdown) - human-readable, browsable

Usage:
    python extract_corpus.py /path/to/repos /path/to/output
"""

import os
import sys
import json
import re
from pathlib import Path
from html.parser import HTMLParser
from typing import Optional
import hashlib

# =============================================================================
# CONFIGURATION
# =============================================================================

# Repos to exclude
EXCLUDED_REPOS = {
    'a11ySlackers',  # Chat logs - needs separate processing
    # Empty/near-empty repos (just READMEs pointing elsewhere)
    'core-aam', 'html-aam', 'svg-aam', 'dpub-aria', 'dpub-aam',
    'graphics-aam', 'graphics-aria', 'mathml-aam', 'pdf-aam',
    'aria-in-html', 'a11y-tracking', 'a11y-request', 'wai-policieslist',
    'wai-bad-demo', 'wai-aria-intro', 'wai-website-plugin',
    'wai-tips-procuring', 'wai-roles-responsibilities',
}

# Non-English repos to exclude
NON_ENGLISH_REPOS = {
    'WCAG21-zh',
    'publ-a11y-display-guide-localizations',
    'cnwa',  # Chinese Web Accessibility
}

# Files to skip
SKIP_FILES = {
    'README.md', 'readme.md', 'README.txt',
    'LICENSE', 'LICENSE.md', 'LICENSE.txt',
    'CONTRIBUTING.md', 'CONTRIBUTING',
    'CODE_OF_CONDUCT.md',
    'CHANGELOG.md', 'CHANGES.md',
    'package.json', 'package-lock.json',
    'tsconfig.json', 'webpack.config.js',
    '.gitignore', '.gitattributes', '.gitmodules',
    '.prettierrc', '.eslintrc', '.editorconfig',
    'Gemfile', 'Gemfile.lock', '_config.yml',
}

# Directories to skip
SKIP_DIRS = {
    '.git', 'node_modules', '__pycache__', '.github',
    'vendor', 'dist', 'build', '_site',
    'test', 'tests', 'spec', 'specs',
    '.idea', '.vscode',
}

# File extensions to process
CONTENT_EXTENSIONS = {'.html', '.md', '.xml', '.txt', '.json'}

# Minimum tokens to include (rough estimate: 1 token ≈ 4 chars)
MIN_CHARS = 4000  # ~1000 tokens

# Maximum tokens before chunking (rough estimate)
MAX_CHARS = 32000  # ~8000 tokens
CHUNK_OVERLAP = 500  # characters

# =============================================================================
# HTML TO MARKDOWN CONVERTER
# =============================================================================

class HTMLToMarkdown(HTMLParser):
    """Simple HTML to Markdown converter focused on accessibility content."""
    
    def __init__(self):
        super().__init__()
        self.result = []
        self.current_text = []
        self.in_pre = False
        self.in_code = False
        self.list_stack = []
        self.skip_content = False
        self.link_href = None
        
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        
        # Skip nav, header, footer, script, style
        if tag in ('nav', 'header', 'footer', 'script', 'style', 'noscript'):
            self.skip_content = True
            return
            
        if self.skip_content:
            return
            
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self._flush_text()
            level = int(tag[1])
            self.result.append('\n' + '#' * level + ' ')
        elif tag == 'p':
            self._flush_text()
            self.result.append('\n\n')
        elif tag == 'br':
            self.result.append('\n')
        elif tag == 'strong' or tag == 'b':
            self.current_text.append('**')
        elif tag == 'em' or tag == 'i':
            self.current_text.append('*')
        elif tag == 'code' and not self.in_pre:
            self.current_text.append('`')
            self.in_code = True
        elif tag == 'pre':
            self._flush_text()
            self.result.append('\n\n```\n')
            self.in_pre = True
        elif tag == 'a':
            self.link_href = attrs_dict.get('href', '')
            self.current_text.append('[')
        elif tag == 'ul':
            self._flush_text()
            self.list_stack.append('ul')
            self.result.append('\n')
        elif tag == 'ol':
            self._flush_text()
            self.list_stack.append(1)
            self.result.append('\n')
        elif tag == 'li':
            self._flush_text()
            indent = '  ' * (len(self.list_stack) - 1)
            if self.list_stack and self.list_stack[-1] == 'ul':
                self.result.append(f'\n{indent}- ')
            elif self.list_stack:
                num = self.list_stack[-1]
                self.result.append(f'\n{indent}{num}. ')
                self.list_stack[-1] = num + 1
        elif tag == 'blockquote':
            self._flush_text()
            self.result.append('\n\n> ')
        elif tag == 'table':
            self._flush_text()
            self.result.append('\n\n')
        elif tag == 'tr':
            self.result.append('\n|')
        elif tag == 'th' or tag == 'td':
            self.current_text.append(' ')
        elif tag == 'dt':
            self._flush_text()
            self.result.append('\n\n**')
        elif tag == 'dd':
            self._flush_text()
            self.result.append('\n: ')
            
    def handle_endtag(self, tag):
        if tag in ('nav', 'header', 'footer', 'script', 'style', 'noscript'):
            self.skip_content = False
            return
            
        if self.skip_content:
            return
            
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self._flush_text()
            self.result.append('\n')
        elif tag == 'strong' or tag == 'b':
            self.current_text.append('**')
        elif tag == 'em' or tag == 'i':
            self.current_text.append('*')
        elif tag == 'code' and not self.in_pre:
            self.current_text.append('`')
            self.in_code = False
        elif tag == 'pre':
            self._flush_text()
            self.result.append('\n```\n')
            self.in_pre = False
        elif tag == 'a':
            self.current_text.append(f']({self.link_href})')
            self.link_href = None
        elif tag == 'ul' or tag == 'ol':
            self._flush_text()
            if self.list_stack:
                self.list_stack.pop()
            self.result.append('\n')
        elif tag == 'th' or tag == 'td':
            self.current_text.append(' |')
        elif tag == 'thead':
            self._flush_text()
            # Add markdown table separator
            self.result.append('\n|---|')
        elif tag == 'dt':
            self.current_text.append('**')
            
    def handle_data(self, data):
        if self.skip_content:
            return
        if self.in_pre:
            self.result.append(data)
        else:
            # Normalize whitespace
            text = re.sub(r'\s+', ' ', data)
            if text.strip():
                self.current_text.append(text)
                
    def _flush_text(self):
        if self.current_text:
            self.result.append(''.join(self.current_text))
            self.current_text = []
            
    def get_markdown(self):
        self._flush_text()
        text = ''.join(self.result)
        # Clean up excessive newlines
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()


def html_to_markdown(html_content: str) -> str:
    """Convert HTML content to Markdown."""
    parser = HTMLToMarkdown()
    try:
        parser.feed(html_content)
        return parser.get_markdown()
    except Exception as e:
        # Fallback: strip tags crudely
        text = re.sub(r'<script[^>]*>.*?</script>', '', html_content, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()


def extract_json_content(json_content: str) -> Optional[str]:
    """Extract readable content from JSON files."""
    try:
        data = json.loads(json_content)
        
        # Handle different JSON structures
        if isinstance(data, dict):
            # Look for content-like fields
            content_fields = ['content', 'text', 'description', 'body', 'abstract',
                            'title', 'name', 'label', 'message']
            extracted = []
            
            def extract_recursive(obj, depth=0):
                if depth > 10:  # Prevent infinite recursion
                    return
                if isinstance(obj, dict):
                    for key, value in obj.items():
                        if key.lower() in content_fields and isinstance(value, str):
                            if len(value) > 50:  # Skip short values
                                extracted.append(f"{key}: {value}")
                        elif isinstance(value, (dict, list)):
                            extract_recursive(value, depth + 1)
                elif isinstance(obj, list):
                    for item in obj:
                        extract_recursive(item, depth + 1)
            
            extract_recursive(data)
            
            if extracted:
                return '\n\n'.join(extracted)
                
        return None
    except json.JSONDecodeError:
        return None


def clean_xml_content(xml_content: str) -> str:
    """Extract text content from XML (primarily WCAG techniques)."""
    # Remove XML declaration and processing instructions
    text = re.sub(r'<\?[^>]+\?>', '', xml_content)
    # Remove CDATA markers but keep content
    text = re.sub(r'<!\[CDATA\[', '', text)
    text = re.sub(r'\]\]>', '', text)
    # Convert to markdown-ish
    return html_to_markdown(text)


# =============================================================================
# CONTENT CLASSIFICATION
# =============================================================================

def classify_content(repo: str, filepath: str) -> str:
    """Classify content type based on repo and path."""
    path_lower = filepath.lower()
    
    # WCAG repo
    if repo == 'wcag':
        if '/techniques/' in path_lower:
            return 'technique'
        elif '/understanding/' in path_lower:
            return 'understanding'
        elif 'guidelines' in path_lower:
            return 'guideline'
        elif 'working-examples' in path_lower:
            return 'example'
    
    # ARIA specs
    elif repo == 'aria':
        if 'aam' in path_lower:
            return 'aam'  # Accessibility API Mapping
        elif 'practices' in path_lower:
            return 'practice'
        else:
            return 'spec'
    
    # ARIA Practices
    elif repo in ('aria-practices', 'wai-aria-practices'):
        if '/patterns/' in path_lower or '/examples/' in path_lower:
            return 'pattern'
        elif '/practices/' in path_lower:
            return 'practice'
    
    # ACT Rules
    elif 'act-rules' in repo:
        return 'act-rule'
    
    # COGA
    elif repo in ('coga', 'wai-coga'):
        if 'design-guide' in path_lower or 'pattern' in path_lower:
            return 'coga-pattern'
        else:
            return 'coga'
    
    # MDN
    elif repo == 'mdn-content':
        if '/accessibility/' in path_lower:
            return 'mdn-accessibility'
        elif '/aria/' in path_lower:
            return 'mdn-aria'
        elif '/html/' in path_lower:
            return 'mdn-html'
        elif '/css/' in path_lower:
            return 'mdn-css'
        else:
            return 'mdn'
    
    # WAI Website content
    elif repo == 'wai-website':
        if '/tutorials/' in path_lower:
            return 'tutorial'
        elif '/curricula/' in path_lower:
            return 'curriculum'
        elif '/fundamentals/' in path_lower:
            return 'fundamentals'
        elif '/tips/' in path_lower:
            return 'tip'
    
    # WCAG 3
    elif repo in ('wcag3', 'silver'):
        return 'wcag3'
    
    # UAAG
    elif repo == 'UAAG':
        return 'uaag'
    
    # Default
    return 'general'


# =============================================================================
# EXTRACTION
# =============================================================================

def should_skip_file(filepath: Path) -> bool:
    """Check if file should be skipped."""
    # Check filename
    if filepath.name in SKIP_FILES:
        return True
    
    # Check if in skip directory
    for part in filepath.parts:
        if part in SKIP_DIRS:
            return True
    
    # Check extension
    if filepath.suffix.lower() not in CONTENT_EXTENSIONS:
        return True
    
    # Skip test files
    if 'test' in filepath.name.lower() and filepath.suffix in ('.html', '.json'):
        return True
    
    # Skip translation files (often named with locale)
    if re.search(r'\.(fr|de|es|ja|ko|zh|pt|it|ru|ar|nl)\.(md|html)$', filepath.name.lower()):
        return True
    
    # Skip localized content in _data folders
    if '/_data/' in str(filepath) and filepath.suffix == '.json':
        # Keep only English
        if not filepath.name.startswith('en'):
            return True
    
    return False


def extract_content(filepath: Path) -> Optional[str]:
    """Extract and clean content from a file."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except Exception as e:
        print(f"  Error reading {filepath}: {e}", file=sys.stderr)
        return None
    
    if not content.strip():
        return None
    
    ext = filepath.suffix.lower()
    
    if ext == '.html':
        return html_to_markdown(content)
    elif ext == '.md':
        # Already markdown, just clean up
        # Remove YAML frontmatter
        content = re.sub(r'^---\n.*?\n---\n', '', content, flags=re.DOTALL)
        return content.strip()
    elif ext == '.xml':
        return clean_xml_content(content)
    elif ext == '.json':
        return extract_json_content(content)
    elif ext == '.txt':
        return content.strip()
    
    return None


def chunk_content(text: str, max_chars: int = MAX_CHARS, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Split long content into chunks with overlap."""
    if len(text) <= max_chars:
        return [text]
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + max_chars
        
        if end >= len(text):
            chunks.append(text[start:])
            break
        
        # Try to break at paragraph
        break_point = text.rfind('\n\n', start + max_chars // 2, end)
        if break_point == -1:
            # Try to break at sentence
            break_point = text.rfind('. ', start + max_chars // 2, end)
        if break_point == -1:
            break_point = end
        
        chunks.append(text[start:break_point])
        start = break_point - overlap
    
    return chunks


def generate_doc_id(repo: str, filepath: str, chunk_idx: int = 0) -> str:
    """Generate unique document ID."""
    content = f"{repo}:{filepath}:{chunk_idx}"
    return hashlib.md5(content.encode()).hexdigest()[:12]


# =============================================================================
# MAIN EXTRACTION
# =============================================================================

def extract_corpus(input_dir: Path, output_dir: Path):
    """Extract corpus from repos."""
    
    training_dir = output_dir / 'training'
    reference_dir = output_dir / 'reference'
    
    training_dir.mkdir(parents=True, exist_ok=True)
    reference_dir.mkdir(parents=True, exist_ok=True)
    
    jsonl_path = training_dir / 'corpus.jsonl'
    
    stats = {
        'repos_processed': 0,
        'files_processed': 0,
        'files_skipped': 0,
        'documents_created': 0,
        'chunks_created': 0,
        'total_chars': 0,
        'by_type': {},
        'by_repo': {},
    }
    
    excluded = EXCLUDED_REPOS | NON_ENGLISH_REPOS
    
    with open(jsonl_path, 'w', encoding='utf-8') as jsonl_file:
        
        # Iterate through repos
        for repo_path in sorted(input_dir.iterdir()):
            if not repo_path.is_dir():
                continue
            
            repo_name = repo_path.name
            
            if repo_name in excluded:
                print(f"Skipping excluded repo: {repo_name}")
                continue
            
            if repo_name.startswith('.'):
                continue
            
            print(f"\nProcessing: {repo_name}")
            stats['repos_processed'] += 1
            stats['by_repo'][repo_name] = {'files': 0, 'chars': 0}
            
            # Walk through files
            for filepath in repo_path.rglob('*'):
                if not filepath.is_file():
                    continue
                
                if should_skip_file(filepath):
                    stats['files_skipped'] += 1
                    continue
                
                # Extract content
                content = extract_content(filepath)
                
                if not content or len(content) < MIN_CHARS:
                    stats['files_skipped'] += 1
                    continue
                
                stats['files_processed'] += 1
                
                # Get relative path within repo
                rel_path = str(filepath.relative_to(repo_path))
                
                # Classify content
                content_type = classify_content(repo_name, rel_path)
                
                # Chunk if needed
                chunks = chunk_content(content)
                
                for chunk_idx, chunk in enumerate(chunks):
                    doc_id = generate_doc_id(repo_name, rel_path, chunk_idx)
                    
                    # Training document
                    doc = {
                        'id': doc_id,
                        'text': chunk,
                        'source': repo_name,
                        'path': rel_path,
                        'type': content_type,
                    }
                    
                    if len(chunks) > 1:
                        doc['chunk'] = chunk_idx + 1
                        doc['total_chunks'] = len(chunks)
                    
                    jsonl_file.write(json.dumps(doc, ensure_ascii=False) + '\n')
                    
                    stats['chunks_created'] += 1
                    stats['total_chars'] += len(chunk)
                    stats['by_type'][content_type] = stats['by_type'].get(content_type, 0) + 1
                
                stats['documents_created'] += 1
                stats['by_repo'][repo_name]['files'] += 1
                stats['by_repo'][repo_name]['chars'] += len(content)
                
                # Write reference markdown
                ref_path = reference_dir / repo_name / rel_path
                if ref_path.suffix != '.md':
                    ref_path = ref_path.with_suffix('.md')
                
                ref_path.parent.mkdir(parents=True, exist_ok=True)
                
                try:
                    with open(ref_path, 'w', encoding='utf-8') as ref_file:
                        # Add metadata header
                        ref_file.write(f"---\n")
                        ref_file.write(f"source: {repo_name}\n")
                        ref_file.write(f"path: {rel_path}\n")
                        ref_file.write(f"type: {content_type}\n")
                        ref_file.write(f"---\n\n")
                        ref_file.write(content)
                except Exception as e:
                    print(f"  Error writing reference: {e}", file=sys.stderr)
    
    # Write stats
    stats_path = output_dir / 'extraction_stats.json'
    with open(stats_path, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2)
    
    # Print summary
    print("\n" + "=" * 60)
    print("EXTRACTION COMPLETE")
    print("=" * 60)
    print(f"Repos processed:    {stats['repos_processed']}")
    print(f"Files processed:    {stats['files_processed']}")
    print(f"Files skipped:      {stats['files_skipped']}")
    print(f"Documents created:  {stats['documents_created']}")
    print(f"Chunks created:     {stats['chunks_created']}")
    print(f"Total characters:   {stats['total_chars']:,}")
    print(f"Est. tokens:        {stats['total_chars'] // 4:,}")
    print()
    print("By content type:")
    for content_type, count in sorted(stats['by_type'].items(), key=lambda x: -x[1]):
        print(f"  {content_type}: {count}")
    print()
    print(f"Output:")
    print(f"  Training: {jsonl_path}")
    print(f"  Reference: {reference_dir}")
    print(f"  Stats: {stats_path}")


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <input_repos_dir> <output_dir>")
        print(f"Example: {sys.argv[0]} ~/repos/wcag ~/a11y-corpus")
        sys.exit(1)
    
    input_dir = Path(sys.argv[1]).expanduser().resolve()
    output_dir = Path(sys.argv[2]).expanduser().resolve()
    
    if not input_dir.exists():
        print(f"Error: Input directory does not exist: {input_dir}")
        sys.exit(1)
    
    print(f"Input:  {input_dir}")
    print(f"Output: {output_dir}")
    print()
    
    extract_corpus(input_dir, output_dir)
