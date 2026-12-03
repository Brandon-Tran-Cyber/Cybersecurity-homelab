"""Summarize synthetic authentication JSONL records."""
import argparse
import json


def summarize(lines):
    counts = dict(valid=0, failure=0, success=0, invalid=0)
    for line in lines:
        try:
            record = json.loads(line)
            if not isinstance(record, dict) or record.get('outcome') not in ('success', 'failure'):
                raise ValueError('invalid outcome')
            counts['valid'] += 1
            counts[record['outcome']] += 1
        except (ValueError, TypeError):
            counts['invalid'] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    args = parser.parse_args()
    with open(args.file, encoding='utf-8') as source:
        print(json.dumps(summarize(source), indent=2))


if __name__ == '__main__':
    main()
