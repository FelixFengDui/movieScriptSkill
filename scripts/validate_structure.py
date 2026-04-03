#!/usr/bin/env python3
"""
Film Screenplay Structure Validator
Checks a screenplay text for key structural elements.
Usage: python validate_structure.py screenplay.txt
"""

import sys
import re

def validate_screenplay(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        lines = content.split('\n')

    results = {}
    warnings = []

    # Check for scene headings
    sluglines = [l for l in lines if re.match(r'^(INT\.|EXT\.|INT\./EXT\.)', l.strip())]
    results['scene_count'] = len(sluglines)

    # Check for FADE IN / FADE OUT
    results['has_fade_in'] = 'FADE IN:' in content
    results['has_fade_out'] = 'FADE OUT.' in content or 'FADE TO BLACK.' in content

    # Estimate page count (rough: 55 lines per page)
    results['estimated_pages'] = round(len(lines) / 55)

    # Check for "we see" / "we hear" (amateur tells)
    we_see = len(re.findall(r'\bwe see\b|\bwe hear\b', content, re.IGNORECASE))
    if we_see > 0:
        warnings.append(f'Found {we_see} instance(s) of "we see/we hear" — remove these.')

    # Check for camera directions (amateur tells)
    cam_directions = len(re.findall(r'\b(CLOSE ON|PAN TO|ZOOM IN|DOLLY|TRACKING SHOT)\b', content))
    if cam_directions > 0:
        warnings.append(f'Found {cam_directions} camera direction(s) — remove unless you are the director.')

    # Check for overlong action blocks
    action_block_count = 0
    current_block = 0
    for line in lines:
        if line.strip() == '':
            if current_block > 4:
                action_block_count += 1
            current_block = 0
        elif not line.startswith(' ') and line.strip():
            current_block += 1
    if action_block_count > 0:
        warnings.append(f'{action_block_count} action block(s) exceed 4 lines — consider breaking them up.')

    # Report
    print("=" * 50)
    print("SCREENPLAY STRUCTURE REPORT")
    print("=" * 50)
    print(f"  Scene count     : {results['scene_count']}")
    print(f"  Estimated pages : {results['estimated_pages']}")
    print(f"  FADE IN present : {results['has_fade_in']}")
    print(f"  FADE OUT present: {results['has_fade_out']}")
    print()

    if results['estimated_pages'] < 85:
        warnings.append(f'Script may be short ({results["estimated_pages"]} pages). Feature target: 90–120.')
    elif results['estimated_pages'] > 125:
        warnings.append(f'Script may be long ({results["estimated_pages"]} pages). Consider trimming.')

    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  ⚠ {w}")
    else:
        print("  ✓ No structural issues detected.")

    print("=" * 50)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python validate_structure.py <screenplay.txt>")
        sys.exit(1)
    validate_screenplay(sys.argv[1])
