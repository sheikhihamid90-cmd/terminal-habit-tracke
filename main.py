import argparse
import json
from pathlib import Path

DATA_FILE = Path('habits.json')


def load_data():
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text(encoding='utf-8'))


def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding='utf-8')


def add_habit(name):
    data = load_data()
    if name not in data:
        data[name] = False
        save_data(data)
        print(f'Added habit: {name}')
    else:
        print('Habit already exists.')


def mark_done(name):
    data = load_data()
    if name in data:
        data[name] = True
        save_data(data)
        print(f'Marked as done: {name}')
    else:
        print('Habit not found.')


def list_habits():
    data = load_data()
    if not data:
        print('No habits found.')
        return
    for habit, done in data.items():
        status = '✅' if done else '⬜'
        print(f'{status} {habit}')


def main():
    parser = argparse.ArgumentParser(description='Terminal habit tracker')
    subparsers = parser.add_subparsers(dest='command')

    add_parser = subparsers.add_parser('add')
    add_parser.add_argument('name')

    done_parser = subparsers.add_parser('done')
    done_parser.add_argument('name')

    subparsers.add_parser('list')

    args = parser.parse_args()

    if args.command == 'add':
        add_habit(args.name)
    elif args.command == 'done':
        mark_done(args.name)
    elif args.command == 'list':
        list_habits()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
