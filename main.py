import os
import sys

LINE = "I test apps with real grandmas until they stop calling their grandsons to fix the thing"

def main() -> int:
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = LINE + '\n'
    
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError('content validation failed')
    
    out_path = os.sep.join([out_dir, 'entry.txt'])
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            fallback = '/output/entry.txt'
            os.makedirs('/output', exist_ok=True)
            with open(fallback, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    
    print(f'{out_path} {len(content)}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
