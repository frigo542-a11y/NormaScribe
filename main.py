import argparse
import sys
from scribe import NormaScribe, TextLine

def main():
    parser = argparse.ArgumentParser(
        description="NormaScribe Elite: Cinematic Typography Engine for SMM Automations.",
        epilog="Sentinel Architect Standard 2026"
    )
    
    parser.add_argument("--text", "-t", required=True, help="Text to render")
    parser.add_argument("--subtext", "-s", help="Secondary text line")
    parser.add_argument("--output", "-o", default="output.png", help="Output filename")
    parser.add_argument("--size", type=int, default=72, help="Font size for main text")
    parser.add_argument("--anchor", type=float, default=0.5, help="Vertical anchor (0.0 to 1.0)")
    parser.add_argument("--color", default="255,255,255,255", help="RGBA color (comma-separated)")

    args = parser.parse_args()

    # Parse color
    try:
        rgba = tuple(map(int, args.color.split(',')))
        if len(rgba) != 4:
            raise ValueError
    except Exception:
        print("Error: Color must be RGBA (e.g. 255,255,255,255)")
        sys.exit(1)

    # Initialize Engine
    scribe = NormaScribe()
    
    lines = [
        TextLine(args.text, args.size, args.anchor, color=rgba, wrap_width=20)
    ]
    
    if args.subtext:
        # Automatically place subtext below the main text
        lines.append(
            TextLine(args.subtext, int(args.size * 0.6), args.anchor + 0.1, wrap_width=25)
        )

    print(f"--- NormaScribe Elite | Orchestrating Scene ---")
    print(f"Target: {args.output}")
    print(f"Focus: '{args.text}'")
    
    try:
        scribe.render(args.output, lines)
        print(f"--- SUCCESS: Cinematic Layer Rooted ---")
    except Exception as e:
        print(f"--- FAILURE: Orchestration failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
